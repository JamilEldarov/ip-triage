<p align="center">
  <img src="assets/icon.svg" width="120" alt="IP Triage ikonu">
</p>

# IP Triage

`ips.txt` və ya SSH log faylındakı IP-ləri AbuseIPDB-də yoxlayır, nəticəni terminalda rəngli cədvəl kimi göstərir və `report.csv` faylına yazır.

<p align="center">
  <img src="assets/terminal-output.png" width="700" alt="IP Triage-in terminalda rəngli nəticə cədvəli">
</p>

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

SSH log faylını yoxlamaq üçün onun adını əmrə əlavə edin:

```bash
python3 ip_checker.py sample_auth.log
```

Skript log-dakı `Failed password` sətirlərini tapır və hər IP-nin uğursuz giriş sayını da göstərir.

`sample_auth.log` təlim üçün hazırlanmış nümunədir, **oradakı hadisələr uydurmadır**:

- `1.1.220.166`, `1.13.79.144` və `1.14.1.5` real IP-lərdir. 31 dekabr 2026-da blocklist.de siyahısında idilər və AbuseIPDB balları 100 idi. Bal zamanla dəyişə bilər.
- `203.0.113.45` və `198.51.100.7` sənədləşdirmə üçün ayrılıb və API-yə göndərilmir.

Bu log üzərində nümunə araşdırma: [SSH brute force hesabatı](reports/ssh-brute-force.md).

## Nəticələr

Terminalda ən yüksək bal yuxarıda göstərilir. Bal eynidirsə, uğursuz girişi çox olan IP əvvəl gəlir.

| Nəticə | Rəng | Mənası |
|---|---|---|
| `TEHLUKELI` | Qırmızı | Bal 75-100 |
| `SUBHELI` | Sarı | Bal 25-74 |
| `ASAGI RISK` | Yaşıl | Bal 0-24 |
| `DAXILI/XUSUSI IP` | Solğun | İnternetdə istifadə olunmayan IP, API-yə göndərilmir |
| `YANLIS FORMAT` | Solğun | Düzgün IP deyil |
| `XETA: ...` | Solğun | API sorğusu alınmadı |

Hədlər təlim üçün seçilib, AbuseIPDB-nin rəsmi hədləri deyil.
