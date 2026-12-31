# Araşdırma hesabatı: SSH brute force cəhdləri

> **Qeyd:** bu, təlim araşdırmasıdır. Log-dakı hadisələr uydurmadır, hücumçu IP-lərin AbuseIPDB məlumatları isə realdır (31 dekabr 2026).

## Xülasə

31 dekabrda 10:04:01-10:06:07 arasında üç xarici IP-dən serverin SSH xidmətinə 10 uğursuz giriş cəhdi olub. Qısa intervallar və ümumi istifadəçi adları avtomatlaşdırılmış brute force hücumuna uyğundur. Mövcud log-da bu IP-lərdən uğurlu giriş görünmür.

| | |
|---|---|
| **Risk** | Orta: hücum əlaməti var, uğurlu giriş görünmür |
| **Mənbə** | `sample_auth.log` |
| **MITRE ATT&CK** | T1110 (Brute Force) |

## Zaman xətti

| Vaxt | IP | Cəhd | Sınanan istifadəçilər |
|---|---|---|---|
| 10:04:01-10:04:11 | `1.1.220.166` | 5 | `root` (2), `admin`, `test`, `oracle` |
| 10:05:20-10:05:29 | `1.13.79.144` | 3 | `root` (2), `ubuntu` |
| 10:06:02-10:06:07 | `1.14.1.5` | 2 | `root` (2) |

## IP reputasiyası (AbuseIPDB)

| IP | Bal | Şikayət | Ölkə |
|---|---|---|---|
| `1.1.220.166` | 100 | 2655 | TH |
| `1.13.79.144` | 100 | 242 | CN |
| `1.14.1.5` | 100 | 96 | CN |

Üç IP də blocklist.de-nin SSH hücumları siyahısında idi. Ölkə IP-nin qeydiyyatını göstərir, hücumçunun kim olduğunu sübut etmir.

## Analiz

- **Sürət:** eyni IP-dən cəhdlər arasında 2-5 saniyə var. Bu, avtomatik alətə uyğundur.
- **İstifadəçi adları:** `root`, `admin`, `test`, `oracle` və `ubuntu` hücumlarda tez-tez sınanan adlardır. `root`-dan başqa hamısı `invalid user` kimi qeyd olunub, yəni serverdə belə istifadəçilər yoxdur.
- **Nəticə:** bu IP-lərdən `Accepted` sətri yoxdur.

## Digər müşahidələr

- `203.0.113.45`: 7 saniyədə 3 uğursuz cəhd (`root`, `admin`). Davranışı oxşardır, amma sənədləşdirmə üçün ayrılmış IP olduğundan reputasiyası yoxlanmayıb.
- `198.51.100.7`: `jamil` üçün 1 uğursuz cəhd. Bundan 25 saniyə əvvəl `jamil` daxili `192.168.1.20` IP-sindən uğurla daxil olub. Bir cəhd hücum demək deyil, amma istifadəçidən bu girişlərin ona aid olub-olmadığı soruşulmalıdır.

## Tövsiyələr

**Dərhal**

1. Bütün log-larda bu IP-lərdən uğurlu giriş (`Accepted`) axtarmaq. Tapılsa, hadisəni dərhal eskalasiya etmək.
2. Üç IP-ni firewall-da bloklamaq.
3. Eyni IP-ləri digər serverlərin log-larında axtarmaq.

**Uzunmüddətli**

1. `root` ilə SSH girişini bağlamaq.
2. Parol əvəzinə SSH key istifadə etmək. Key-lə giriş yoxlandıqdan sonra parolla girişi bağlamaq.
3. Çox cəhd edən IP-ləri avtomatik bloklamaq (məsələn, `fail2ban`).
4. SSH-ı yenilənmiş saxlamaq.

## Məhdudiyyətlər

- Yalnız bir serverin qısa log parçası araşdırılıb.
- SSH log-u sınanan parolları yazmır, ona görə password guessing ilə password spraying-i dəqiq ayırmaq mümkün deyil.
