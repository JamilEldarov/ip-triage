# IP Triage

`ips.txt` faylındakı IP-ləri AbuseIPDB-də yoxlayır və nəticəni `report.csv` faylına yazır.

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

| Nəticə | Mənası |
|---|---|
| `TEHLUKELI` | Bal 75-100 |
| `SUBHELI` | Bal 25-74 |
| `ASAGI RISK` | Bal 0-24 |
| `DAXILI/XUSUSI IP` | İnternetdə istifadə olunmayan IP, API-yə göndərilmir |
| `YANLIS FORMAT` | Düzgün IP deyil |
| `XETA: ...` | API sorğusu alınmadı |

Hədlər təlim üçün seçilib, AbuseIPDB-nin rəsmi hədləri deyil.
