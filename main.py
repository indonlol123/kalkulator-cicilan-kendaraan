"""CLI Python kalkulator cicilan kendaraan: uang muka, pokok kredit, bunga flat, dan angsuran bulanan."""
import argparse
def cicilan(harga,dp_persen,bunga_tahun,bulan):
    dp=harga*dp_persen/100; pokok=harga-dp
    bunga=pokok*bunga_tahun/100*(bulan/12)
    return dp,pokok,(pokok+bunga)/bulan
def main():
    p=argparse.ArgumentParser(description="Cicilan kendaraan"); p.add_argument("harga",type=float); p.add_argument("dp",type=float); p.add_argument("bunga",type=float); p.add_argument("bulan",type=int); a=p.parse_args()
    dp,pokok,angs=cicilan(a.harga,a.dp,a.bunga,a.bulan)
    print(f"Uang muka: Rp{dp:,.0f}\nPokok kredit: Rp{pokok:,.0f}\nAngsuran/bulan: Rp{angs:,.0f}")
if __name__=="__main__": main()
