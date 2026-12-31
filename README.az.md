<p align="center">
  <img src="assets/icon.svg" width="120" alt="IP Triage ikonu">
</p>

# IP Triage

[English](README.md) | **Azərbaycanca**

SSH log-dan uğursuz girişləri tapan, IP-ləri AbuseIPDB-də yoxlayan və hansını əvvəl araşdırmaq lazım olduğunu göstərən Python aləti.

<p align="center">
  <img src="assets/terminal-output.png" width="700" alt="IP Triage-in terminalda rəngli nəticə cədvəli">
</p>

**Nümunə araşdırma:** bu repository-dəki nümunə log əsasında [SSH brute force hesabatı](reports/ssh-brute-force.md).

## İmkanlar

- SSH log-da `Failed password` sətirlərini tapır və hər IP-nin cəhdlərini sayır
- Hər sətirdə bir IP olan sadə siyahını da qəbul edir
- Açıq (public) IP-ləri AbuseIPDB-də yoxlayır (son 90 günün şikayətləri)
- Yanlış və açıq olmayan ünvanları API sorğusu sərf etmədən ayırır
- Nəticələri riskə görə rəngli cədvəldə sıralayır və `report.csv` faylına yazır
- API key-i koddan ayrı saxlayır

## Necə işləyir

```mermaid
flowchart TD
    A["SSH log və ya ips.txt"] --> B["IP-ləri çıxarır"]
    B --> C{"Düzgün və açıq IP?"}
    C -- Bəli --> D["AbuseIPDB yoxlaması"]
    D --> E["Risk səviyyəsi"]
    C -- Xeyr --> F["Qeyd olunur, API-yə getmir"]
    E --> G["Cədvəl və report.csv"]
    F --> G
```

## Quraşdırma

1. Repository-ni yükləyin:

   ```bash
   git clone https://github.com/JamilEldarov/ip-triage.git
   cd ip-triage
   ```

2. Lazımi kitabxanaları quraşdırın:

   ```bash
   pip install -r requirements.txt
   ```

3. [AbuseIPDB](https://www.abuseipdb.com) saytında pulsuz hesab açın və API key yaradın.
4. Nümunə faylı kopyalayın:

   ```bash
   cp .env.example .env
   ```

5. `.env` faylını açın və `your_api_key_here` əvəzinə öz key-inizi yazın.

`.env` faylını heç kimlə paylaşmayın. O, `.gitignore`-dadır, ona görə Git onu götürmür.

## İstifadə

SSH log faylını yoxlamaq:

```bash
python3 ip_checker.py sample_auth.log
```

`ips.txt` faylındakı IP-ləri yoxlamaq:

```bash
python3 ip_checker.py
```

## Nəticələr

Ən yüksək bal yuxarıda göstərilir. Bal eynidirsə, uğursuz girişi çox olan IP əvvəl gəlir.

| Nəticə | Rəng | Mənası |
|---|---|---|
| `TEHLUKELI` | Qırmızı | Bal 75-100 |
| `SUBHELI` | Sarı | Bal 25-74 |
| `ASAGI RISK` | Yaşıl | Bal 0-24 |
| `DAXILI/XUSUSI IP` | Solğun | Daxili və ya xüsusi ayrılmış IP, API-yə göndərilmir |
| `YANLIS FORMAT` | Solğun | Düzgün IP deyil |
| `XETA: ...` | Solğun | API sorğusu alınmadı |

Hədlər təlim üçün seçilib, AbuseIPDB-nin rəsmi hədləri deyil. Aşağı bal IP-nin təhlükəsiz olduğunu sübut etmir, ona görə nəticələrdən araşdırmanın başlanğıcı kimi istifadə edin.

## Nümunə məlumatlar

**`sample_auth.log` faylındakı hadisələr uydurmadır.**

- `1.1.220.166`, `1.13.79.144` və `1.14.1.5` real IP-lərdir. 31 dekabr 2026-da blocklist.de siyahısında idilər və AbuseIPDB balları 100 idi. Bal zamanla dəyişə bilər.
- `203.0.113.45` və `198.51.100.7` sənədləşdirmə üçün ayrılıb və API-yə göndərilmir.
