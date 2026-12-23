// Small GB/GBC core for testing: M-cycle bus timing, scanline renderer, MBC1/MBC5, CGB palettes/banks/double speed/HDMA.
// It records what a real console would punish: VRAM/palette writes in mode 3, OAM writes in modes 2-3.
#include <cstdint>
#include <cstring>
#include <cstdlib>
#include <vector>
typedef uint8_t u8; typedef uint16_t u16; typedef uint32_t u32; typedef uint64_t u64;
struct Ev{u32 type,pc,rom,addr,val,frame,ly,mode;};
struct St{
  u8 vram[2][0x2000],wram[8][0x1000],hram[0x100],oam[0xA0],sram[0x8000],io[0x80],bgp[64],obp[64];
  u8 a,f,b,c,d,e,h,l; u16 sp,pc; bool ime,halt; int eid; u8 ie;
  int bank,ramb,mode1,bank2; bool ramen;
  int dot,ly,mode,wline; bool statline; u32 div; int tacc; bool cgb,dbl; bool hdma; u16 hsrc,hdst; int hlen;
  u64 cyc; u32 frame; u8 joy; bool fdone; u32 off;
};
struct GB{
  St s; std::vector<u8> rom; u32 fb[160*144]; u8 pix[160*144]; // pix: bg palette/colour or 0x80|obj
  std::vector<Ev> ev; u32 mask; u32 watch_lo,watch_hi; u16 ipc; u32 bad[4]; int brk; bool hit; std::vector<u8> cov; int mbc;
  u32 rombank(){int n=rom.size()/0x4000; if(mbc==5) return (s.bank|(s.bank2<<8))%n; int b=s.bank&31; if(!b)b=1; b|=s.bank2<<5; return b%n;}
  u32 romaddr(u16 p){return p<0x4000?p:p<0x8000?rombank()*0x4000+(p&0x3fff):0xF00000|p;}
  void log(int t,u16 a,u8 v){ if((mask>>t&1)&&ev.size()<4000000) ev.push_back({(u32)t,ipc,romaddr(ipc),a,v,s.frame,(u32)s.ly,(u32)s.mode}); }
  bool on(){return s.io[0x40]&0x80;}
  static u32 rgb(u16 c){int r=c&31,g=c>>5&31,b=c>>10&31; return (r<<3|r>>2)<<16|(g<<3|g>>2)<<8|(b<<3|b>>2);}
  u8 shade(u8 p,int c){return p>>(c*2)&3;}
  u16 col(const u8*pal,int p,int c){return pal[p*8+c*2]|pal[p*8+c*2+1]<<8;}
  void line(){
    u8 lc=s.io[0x40]; int y=s.ly; u8 bgc[160],pri[160]; bool win=(lc&0x20)&&s.io[0x4A]<=y&&s.io[0x4B]<=166; bool used=false;
    static const u32 G[4]={0xffffff,0xaaaaaa,0x555555,0};
    for(int x=0;x<160;x++){
      int c=0,at=0; bool en=s.cgb||(lc&1);
      if(en){ int px,py,mb; if(win&&x+7>=s.io[0x4B]){px=x+7-s.io[0x4B];py=s.wline;mb=lc&0x40?0x1C00:0x1800;used=true;}
        else{px=(x+s.io[0x43])&255;py=(y+s.io[0x42])&255;mb=lc&8?0x1C00:0x1800;}
        int m=mb+(py>>3)*32+(px>>3); int t=s.vram[0][m]; at=s.cgb?s.vram[1][m]:0; int ta=lc&0x10?t*16:0x1000+(int8_t)t*16;
        int fy=at&0x40?7-(py&7):py&7, fx=at&0x20?(px&7):7-(px&7); const u8*v=s.vram[at>>3&1]+ta+fy*2; c=(v[0]>>fx&1)|(v[1]>>fx&1)<<1; }
      bgc[x]=c; pri[x]=at&0x80; u32 o=y*160+x; pix[o]=(at&7)<<2|c;
      fb[o]=s.cgb?rgb(col(s.bgp,at&7,c)):G[shade(s.io[0x47],c)];
    }
    if(used)s.wline++;
    if(lc&2){ int H=lc&4?16:8,n=0; int idx[10]; for(int i=0;i<40&&n<10;i++){int sy=s.oam[i*4]-16; if(y>=sy&&y<sy+H)idx[n++]=i;}
      u8 own[160]; int ox[160]; memset(own,0,160);
      for(int k=0;k<n;k++){const u8*o=s.oam+idx[k]*4; int sx=o[1]-8,yy=y-(o[0]-16),at=o[3],t=o[2]; if(H==16)t&=0xFE; if(at&0x40)yy=H-1-yy;
        const u8*v=s.vram[s.cgb?at>>3&1:0]+t*16+yy*2;
        for(int q=0;q<8;q++){int x=sx+q; if(x<0||x>=160)continue; int b=at&0x20?q:7-q; int c=(v[0]>>b&1)|(v[1]>>b&1)<<1; if(!c)continue;
          if(own[x]&&(s.cgb||ox[x]<=sx))continue; own[x]=1; ox[x]=sx;
          bool hide=bgc[x]&&((s.cgb?(lc&1)&&((at&0x80)||pri[x]):(at&0x80)));
          // remember ownership but restore the background when hidden
          u32 p=y*160+x; static u32 bgfb[160];
          (void)bgfb;
          if(hide){ if(s.cgb||1){ u8 pp=pix[p]; if(pp&0x80){} } fb[p]=s.cgb?rgb(col(s.bgp,(bgpal[x]),bgc[x])):G[shade(s.io[0x47],bgc[x])]; continue;}
          pix[p]=0x80|(at&7)<<2|c; fb[p]=s.cgb?rgb(col(s.obp,at&7,c)):G[shade(s.io[at&0x10?0x49:0x48],c)]; } } }
  }
  u8 bgpal[160];
  void statirq(){ u8 st=s.io[0x41]; bool l=((st&0x40)&&s.ly==s.io[0x45])||((st&8)&&s.mode==0)||((st&0x10)&&s.mode==1)||((st&0x20)&&s.mode==2); if(l&&!s.statline)s.io[0x0F]|=2; s.statline=l; }
  void ppu(int n){
    if(!on()){ s.off+=n; if(s.off>=70224){s.off-=70224;s.frame++;s.fdone=true; for(auto&p:fb)p=0xffffff;} return; }
    s.dot+=n;
    if(s.ly<144){ int m=s.dot<80?2:s.dot<252?3:0; if(m!=s.mode){ s.mode=m; if(m==3){ for(int x=0;x<160;x++){ bgpal[x]=palat(x);} line(); } if(m==0&&s.hdma)hblk(); statirq(); } }
    if(s.dot>=456){ s.dot-=456; s.ly++; if(s.ly==144){s.mode=1;s.io[0x0F]|=1;s.frame++;s.fdone=true;} if(s.ly==154){s.ly=0;s.wline=0;} if(s.ly<144)s.mode=2; statirq(); }
  }
  u8 palat(int x){ if(!s.cgb)return 0; u8 lc=s.io[0x40]; int y=s.ly,px,py,mb; bool win=(lc&0x20)&&s.io[0x4A]<=y; if(win&&x+7>=s.io[0x4B]){px=x+7-s.io[0x4B];py=s.wline;mb=lc&0x40?0x1C00:0x1800;} else{px=(x+s.io[0x43])&255;py=(y+s.io[0x42])&255;mb=lc&8?0x1C00:0x1800;} return s.vram[1][mb+(py>>3)*32+(px>>3)]&7; }
  void tick(){ // one M-cycle
    s.cyc+=4; s.div+=4; ppu(s.dbl?2:4);
    u8 tac=s.io[7]; if(tac&4){ static const int P[4]={1024,16,64,256}; s.tacc+=4; if(s.tacc>=P[tac&3]){s.tacc-=P[tac&3]; if(++s.io[5]==0){s.io[5]=s.io[6];s.io[0x0F]|=4;}} }
  }
  void hcopy(){ for(int i=0;i<16;i++) s.vram[s.io[0x4F]&1][(s.hdst+i)&0x1fff]=peek(s.hsrc+i); s.hsrc+=16; s.hdst+=16; for(int i=0;i<(s.dbl?16:8);i++)tickq(); }
  void tickq(){ s.cyc+=4; s.div+=4; s.dot+=s.dbl?2:4; }
  void hblk(){ hcopy(); if(--s.hlen<0){s.hdma=false;s.io[0x55]=0xff;} else s.io[0x55]=s.hlen; }
  int wb(){int b=s.cgb?s.io[0x70]&7:1; return b?b:1;}
  u8 peek(u16 a){
    if(a<0x8000)return rom[romaddr(a)]; if(a<0xA000)return s.vram[s.cgb?s.io[0x4F]&1:0][a&0x1fff]; if(a<0xC000)return s.ramen?s.sram[s.ramb*0x2000+(a&0x1fff)]:0xff;
    if(a<0xD000||(a>=0xE000&&a<0xF000))return s.wram[0][a&0xfff]; if(a<0xFE00)return s.wram[wb()][a&0xfff]; if(a<0xFEA0)return s.oam[a-0xFE00]; if(a<0xFF00)return 0;
    if(a>=0xFF80)return a==0xFFFF?s.ie:s.hram[a&0xff];
    switch(a&0xff){case 0:{u8 p=s.io[0]&0x30,r=0xF; if(!(p&0x10))r&=~(s.joy&15); if(!(p&0x20))r&=~(s.joy>>4); return 0xC0|p|r;}
      case 4:return s.div>>8; case 0x0F:return s.io[0x0F]|0xE0; case 0x41:return 0x80|(s.io[0x41]&0x78)|(on()&&s.ly==s.io[0x45]?4:0)|(on()?s.mode:0); case 0x44:return on()?s.ly:0;
      case 0x4D:return s.cgb?(s.dbl?0x80:0)|0x7E|(s.io[0x4D]&1):0xff; case 0x69:return s.bgp[s.io[0x68]&63]; case 0x6B:return s.obp[s.io[0x6A]&63]; case 0x4F:return s.cgb?0xFE|s.io[0x4F]:0xff;}
    return s.io[a&0x7f];
  }
  u8 rd(u16 a){ tick(); if(a>=0x8000&&a<0xA000&&on()&&s.mode==3){bad[3]++;log(7,a,0);return 0xff;} if((mask>>8&1)&&a>=watch_lo&&a<=watch_hi)log(8,a,peek(a)); return peek(a); }
  void wr(u16 a,u8 v){ tick();
    if(a<0x8000){ if(mbc==5){ if(a<0x2000)s.ramen=(v&15)==10; else if(a<0x3000)s.bank=v; else if(a<0x4000)s.bank2=v&1; else if(a<0x6000)s.ramb=v&3; }
      else { if(a<0x2000)s.ramen=(v&15)==10; else if(a<0x4000)s.bank=v&31; else if(a<0x6000)s.bank2=v&3; } return; }
    if((mask>>9&1)&&a>=watch_lo&&a<=watch_hi)log(9,a,v);
    if(a<0xA000){ log(a<0x9800?0:1,a|(s.io[0x4F]&1&&s.cgb?0x10000>>1&0:0),v); if(on()&&s.mode==3){bad[0]++;log(5,a,v);return;} s.vram[s.cgb?s.io[0x4F]&1:0][a&0x1fff]=v; return; }
    if(a<0xC000){ if(s.ramen)s.sram[s.ramb*0x2000+(a&0x1fff)]=v; return; }
    if(a<0xD000||(a>=0xE000&&a<0xF000)){s.wram[0][a&0xfff]=v;return;} if(a<0xFE00){s.wram[wb()][a&0xfff]=v;return;}
    if(a<0xFEA0){ log(2,a,v); if(on()&&s.mode>=2&&s.mode<4){bad[1]++;log(6,a,v);return;} s.oam[a-0xFE00]=v; return; } if(a<0xFF00)return;
    if(a>=0xFF80){ if(a==0xFFFF)s.ie=v; else s.hram[a&0xff]=v; return; }
    int r=a&0xff; if(r>=0x40&&r<0x70)log(3,a,v);
    switch(r){case 4:s.div=0;return; case 0x40:{bool w=on();s.io[0x40]=v; if(w&&!(v&0x80)){ if(s.ly<144)bad[2]++; s.ly=0;s.dot=0;s.mode=0;s.wline=0;s.off=0;} else if(!w&&(v&0x80)){s.ly=0;s.dot=4;s.mode=2;s.wline=0;statirq();} return;}
      case 0x41:s.io[0x41]=v&0x78;statirq();return; case 0x44:return; case 0x45:s.io[0x45]=v; if(on())statirq(); return;
      case 0x46:{s.io[0x46]=v; for(int i=0;i<160;i++)s.oam[i]=peek((v<<8)+i); return;}
      case 0x4F:s.io[0x4F]=v&1;return;
      case 0x55:if(!s.cgb)return; {if(s.hdma&&!(v&0x80)){s.hdma=false;s.io[0x55]=0x80|s.hlen;return;} s.hsrc=(s.io[0x51]<<8|s.io[0x52])&0xfff0; s.hdst=(s.io[0x53]<<8|s.io[0x54])&0x1ff0; s.hlen=v&0x7f;
        if(v&0x80){s.hdma=true;s.io[0x55]=v&0x7f;} else {int n=s.hlen+1; while(n--){ if(on()&&s.mode==3)bad[0]++; for(int i=0;i<16;i++)s.vram[s.io[0x4F]&1][(s.hdst+i)&0x1fff]=peek(s.hsrc+i); s.hsrc+=16;s.hdst+=16; for(int i=0;i<(s.dbl?16:8);i++)tick(); } s.io[0x55]=0xff;} return;}
      case 0x69:case 0x6B:{ u8&ix=s.io[r-1]; if(on()&&s.mode==3){bad[0]++;log(5,a,v);} else (r==0x69?s.bgp:s.obp)[ix&63]=v; if(ix&0x80)ix=0x80|((ix+1)&63); return;}
      case 0x4D:s.io[0x4D]=(s.io[0x4D]&0x80)|(v&1);return;}
    s.io[a&0x7f]=v;
  }
  u8 im(){return rd(s.pc++);} u16 im2(){u8 l=im();return l|im()<<8;}
  void push(u16 v){tick();wr(--s.sp,v>>8);wr(--s.sp,v);} u16 pop(){u8 l=rd(s.sp++);return l|rd(s.sp++)<<8;}
  u16 HL(){return s.h<<8|s.l;} void HL(u16 v){s.h=v>>8;s.l=v;}
  u8 gr(int i){switch(i){case 0:return s.b;case 1:return s.c;case 2:return s.d;case 3:return s.e;case 4:return s.h;case 5:return s.l;case 6:return rd(HL());}return s.a;}
  void sr(int i,u8 v){switch(i){case 0:s.b=v;break;case 1:s.c=v;break;case 2:s.d=v;break;case 3:s.e=v;break;case 4:s.h=v;break;case 5:s.l=v;break;case 6:wr(HL(),v);break;default:s.a=v;}}
  u16 grr(int i){return i==0?s.b<<8|s.c:i==1?s.d<<8|s.e:i==2?HL():s.sp;} void srr(int i,u16 v){if(i==0){s.b=v>>8;s.c=v;}else if(i==1){s.d=v>>8;s.e=v;}else if(i==2)HL(v);else s.sp=v;}
  void fl(bool z,bool n,bool h,bool c){s.f=z<<7|n<<6|h<<5|c<<4;} bool cc(int y){bool r=y&2?s.f>>4&1:s.f>>7&1;return y&1?r:!r;}
  void alu(int y,u8 v){int c=s.f>>4&1,r;switch(y){case 0:c=0;case 1:r=s.a+v+c;fl(!(r&255),0,(s.a&15)+(v&15)+c>15,r>255);s.a=r;break;
    case 2:case 7:c=0;case 3:r=s.a-v-c;fl(!(r&255),1,(s.a&15)-(v&15)-c<0,r<0);if(y!=7)s.a=r;break;case 4:s.a&=v;fl(!s.a,0,1,0);break;case 5:s.a^=v;fl(!s.a,0,0,0);break;case 6:s.a|=v;fl(!s.a,0,0,0);}}
  u8 rot(int y,u8 v){int c=s.f>>4&1,o;switch(y){case 0:o=v>>7;v=v<<1|o;break;case 1:o=v&1;v=v>>1|o<<7;break;case 2:o=v>>7;v=v<<1|c;break;case 3:o=v&1;v=v>>1|c<<7;break;case 4:o=v>>7;v<<=1;break;case 5:o=v&1;v=(v>>1)|(v&0x80);break;case 6:o=0;v=v<<4|v>>4;break;default:o=v&1;v>>=1;}fl(!v,0,0,o);return v;}
  void step(){
    u8 pend=s.io[0x0F]&s.ie&31;
    if(pend){ s.halt=false; if(s.ime){ s.ime=false; int i=__builtin_ctz(pend); s.io[0x0F]&=~(1<<i); tick();tick(); push(s.pc); s.pc=0x40+i*8; } }
    if(s.halt){tick();return;}
    if(s.eid&&--s.eid==0)s.ime=true;
    ipc=s.pc; if((mask>>10&1)){u32 ra=romaddr(ipc);if(ra<cov.size())cov[ra]=1;} if((int)romaddr(ipc)==brk)hit=true;
    u8 o=im(); int x=o>>6,y=o>>3&7,z=o&7;
    if(x==1){ if(o==0x76){s.halt=true;} else sr(y,gr(z)); return; }
    if(x==2){ alu(y,gr(z)); return; }
    if(x==0)switch(z){
      case 0: if(y==0)return; if(y==1){u16 a=im2();wr(a,s.sp);wr(a+1,s.sp>>8);return;} if(y==2){im(); if(s.cgb&&(s.io[0x4D]&1)){s.dbl=!s.dbl;s.io[0x4D]=0;for(int i=0;i<2050;i++)tick();} return;} {int8_t r=im(); if(y==3||cc(y-4)){tick();s.pc+=r;} return;}
      case 1: if(y&1){u32 a=HL(),v=grr(y>>1),r=a+v;s.f=(s.f&0x80)|((a&0xfff)+(v&0xfff)>0xfff?0x20:0)|(r>0xffff?0x10:0);HL(r);tick();}else srr(y>>1,im2());return;
      case 2:{u16 a=y<2?grr(0):y<4?grr(1):HL(); if(y&1)s.a=rd(a);else wr(a,s.a); if(y>=6)HL(a-1);else if(y>=4)HL(a+1);return;}
      case 3:srr(y>>1,grr(y>>1)+(y&1?-1:1));tick();return;
      case 4:{u8 v=gr(y)+1;sr(y,v);s.f=(s.f&0x10)|(v?0:0x80)|((v&15)?0:0x20);return;} case 5:{u8 v=gr(y)-1;sr(y,v);s.f=(s.f&0x10)|0x40|(v?0:0x80)|((v&15)==15?0x20:0);return;}
      case 6:sr(y,im());return;
      default: if(y<4){s.a=rot(y,s.a);s.f&=0x10;return;} if(y==4){int a=s.a,c=s.f&0x10;if(!(s.f&0x40)){if((s.f&0x20)||(a&15)>9)a+=6;if(c||s.a>0x99){a+=0x60;c=0x10;}}else{if(s.f&0x20)a-=6;if(c)a-=0x60;}s.a=a;s.f=(s.f&0x40)|c|(s.a?0:0x80);return;}
        if(y==5){s.a=~s.a;s.f|=0x60;return;} if(y==6){s.f=(s.f&0x80)|0x10;return;} s.f=(s.f&0x80)|((s.f&0x10)^0x10);return; }
    switch(z){
      case 0: if(y<4){tick();if(cc(y)){s.pc=pop();tick();}return;} if(y==4){wr(0xFF00|im(),s.a);return;} if(y==6){s.a=rd(0xFF00|im());return;} {u8 v=im();int r=s.sp+(int8_t)v;fl(0,0,(s.sp&15)+(v&15)>15,(s.sp&255)+v>255);tick();if(y==5){s.sp=r;tick();}else HL(r);return;}
      case 1: if(!(y&1)){u16 v=pop();if(y==6){s.a=v>>8;s.f=v&0xf0;}else srr(y>>1,v);return;} if(y==1){s.pc=pop();tick();}else if(y==3){s.pc=pop();tick();s.ime=true;}else if(y==5)s.pc=HL();else{s.sp=HL();tick();}return;
      case 2: if(y<4){u16 a=im2();if(cc(y)){s.pc=a;tick();}return;} if(y==4)wr(0xFF00|s.c,s.a);else if(y==5)wr(im2(),s.a);else if(y==6)s.a=rd(0xFF00|s.c);else s.a=rd(im2());return;
      case 3: if(y==0){s.pc=im2();tick();}else if(y==1){u8 q=im();int yy=q>>3&7,zz=q&7;u8 v=gr(zz);switch(q>>6){case 0:sr(zz,rot(yy,v));break;case 1:s.f=(s.f&0x10)|0x20|(v>>yy&1?0:0x80);break;case 2:sr(zz,v&~(1<<yy));break;default:sr(zz,v|1<<yy);}}else if(y==6){s.ime=false;s.eid=0;}else if(y==7){if(!s.ime&&!s.eid)s.eid=2;}return;
      case 4: if(y<4){u16 a=im2();if(cc(y)){push(s.pc);s.pc=a;}}return;
      case 5: if(!(y&1))push(y==6?s.a<<8|s.f:grr(y>>1));else if(y==1){u16 a=im2();push(s.pc);s.pc=a;}return;
      case 6: alu(y,im());return; default: push(s.pc);s.pc=y*8; }
  }
  void reset(int model){ memset(&s,0,sizeof s); mbc=rom[0x147]>=0x19?5:1; s.cgb=model&&(rom[0x143]&0x80); s.bank=1; s.pc=0x100; s.sp=0xFFFE; s.a=model?0x11:1; s.f=0xB0; s.c=0x13; s.e=0xD8; s.h=1; s.l=0x4D; if(s.cgb){s.f=0x80;s.b=0;s.c=0;s.d=0xff;s.e=0x56;s.h=0;s.l=0x0d;}
    s.io[0x40]=0x91; s.io[0x47]=0xFC; s.io[0x0F]=1; s.mode=2; memset(s.bgp,0xff,64); memset(bad,0,sizeof bad); ev.clear(); mask=0; brk=-1; hit=false; cov.assign(rom.size(),0); }
};
extern "C"{
 GB*gb_new(const u8*r,int n){GB*g=new GB;g->rom.assign(r,r+n);g->reset(1);return g;} void gb_del(GB*g){delete g;} void gb_reset(GB*g,int m){g->reset(m);}
 int gb_frame(GB*g,int joy,int n){ g->s.joy=joy; g->hit=false; while(n-->0){ g->s.fdone=false; while(!g->s.fdone){g->step(); if(g->hit)return 1;} } return 0; }
 u32*gb_fb(GB*g){return g->fb;} u8*gb_pix(GB*g){return g->pix;} int gb_size(){return sizeof(St);} St*gb_st(GB*g){return &g->s;} void gb_get(GB*g,u8*o){memcpy(o,&g->s,sizeof(St));} void gb_set(GB*g,const u8*i){memcpy(&g->s,i,sizeof(St));}
 int gb_rd(GB*g,int a){return g->peek(a);} void gb_wr(GB*g,int a,int v){u64 c=g->s.cyc;u32 m=g->mask;g->mask=0; if(a>=0xC000&&a<0xD000)g->s.wram[0][a&0xfff]=v; else if(a>=0xD000&&a<0xE000)g->s.wram[g->wb()][a&0xfff]=v; else if(a>=0xFF80&&a<0xFFFF)g->s.hram[a&0xff]=v; g->mask=m;}
 void gb_log(GB*g,u32 m,int lo,int hi){g->mask=m;g->watch_lo=lo;g->watch_hi=hi;} int gb_nev(GB*g){return g->ev.size();} Ev*gb_ev(GB*g){return g->ev.data();} void gb_clr(GB*g){g->ev.clear();}
 u32*gb_bad(GB*g){return g->bad;} void gb_brk(GB*g,int a){g->brk=a;} u8*gb_cov(GB*g){return g->cov.data();} u8*gb_rom(GB*g){return g->rom.data();}
 int gb_reg(GB*g,int i){St&s=g->s;int v[]={s.a,s.f,s.b,s.c,s.d,s.e,s.h,s.l,s.sp,s.pc,(int)g->rombank(),s.ly,(int)s.frame,s.dbl,s.cgb};return v[i];}
 void gb_setpc(GB*g,int p){g->s.pc=p;}
 u8*gb_vram(GB*g,int b){return g->s.vram[b];} u8*gb_oam(GB*g){return g->s.oam;} u8*gb_pal(GB*g,int o){return o?g->s.obp:g->s.bgp;} u8*gb_io(GB*g){return g->s.io;} u8*gb_wram(GB*g){return g->s.wram[0];}
}
