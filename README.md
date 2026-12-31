<p align="center">
  <img src="assets/icon.svg" width="120" alt="IP Triage ikonu">
</p>

# IP Triage

`ips.txt` faylındakı IP-ləri AbuseIPDB-də yoxlayır, nəticəni terminalda rəngli cədvəl kimi göstərir və `report.csv` faylına yazır.

## Quraşdırma

1. [AbuseIPDB](https://www.abuseipdb.com) saytında pulsuz hesab açın və API bölməsində key yaradın.
2. Lazımi kitabxananı quraşdırın:

   ```bash
   pip install -r requirements.txt
   ```

3. Nümunə faylı `.env` adı ilə kopyalayın:

   ```bash
   cp .env.example .env
   ```

4. `.env` faylını açın və `your_api_key_here` əvəzinə öz API key-inizi yazın.

`.env` faylını heç kimlə paylaşmayın. O, `.gitignore`-dadır, ona görə Git onu götürmür.

## İstifadə

Yoxlamaq istədiyiniz IP-ləri `ips.txt` faylına yazın, hər sətirdə bir IP. Sonra:

```bash
python3 ip_checker.py
```

## Nəticələr

Terminalda ən yüksək bal yuxarıda göstərilir.

| Nəticə | Rəng | Mənası |
|---|---|---|
| `TEHLUKELI` | Qırmızı | Bal 75-100 |
| `SUBHELI` | Sarı | Bal 25-74 |
| `ASAGI RISK` | Yaşıl | Bal 0-24 |
| `DAXILI/XUSUSI IP` | Solğun | İnternetdə istifadə olunmayan IP, API-yə göndərilmir |
| `YANLIS FORMAT` | Solğun | Düzgün IP deyil |
| `XETA: ...` | Solğun | API sorğusu alınmadı |

Hədlər təlim üçün seçilib, AbuseIPDB-nin rəsmi hədləri deyil.
