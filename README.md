Hafta 12 guv yaz LAB 1 – Statik Kod Analizi Yarışması
Görev: Gizli Zafiyetleri Tespit Etme
1. Amaç
Bu laboratuvarın amacı; statik kod analizi araçlarını etkin şekilde kullanabilme, karmaşık kod yapıları içinde
gizlenmiş güvenlik zafiyetlerini tespit edebilme ve bulguları profesyonel bir rapor formatında sunabilme
becerisini geliştirmektir.
2. Görev Tanımı
Size verilen advanced_static_analysis adlı Python proje dizininde farklı dosyalara gizlenmiş çok katmanlı
zafiyetler bulunmaktadır.
Bu lab kapsamında:
Görev:
Statik analiz aracı Bandit kullanarak en az 10 farklı güvenlik zafiyetini tespit ediniz ve bunları tanımlayınız.
Teslim Edilecekler:
• Bandit çıktısı (rapor dosyası: bandit_report.txt)
• 10 zafiyetlik analiz raporu (PDF veya .md)
o Dosya adı, satır numarası
o Bandit kural kodu (B301, B602, B307 vb.)
o Zafiyet açıklaması
o Kısa saldırı senaryosu (1–2 cümle)
3. Kullanılacak Komut
Proje kök dizininde:
bandit -r advanced_static_analysis -f screen -o bandit_report.txt
4. Kurallar
1. Sadece Bandit kullanılacaktır.
Manuel kaynak kod değerlendirmesi yapılabilir ancak raporlamada Bandit bulgularına referans
verilmesi zorunludur.
2. Her öğrenci kendi analizini bireysel olarak hazırlamalıdır.
Ortak çalışma, kopya veya içerik paylaşımı değerlendirilmeye alınmaz.
3. Rapordaki her zafiyet farklı olmalıdır; aynı türden tekrar eden hatalar tek bir bulgu olarak kabul
edilir.
4. 5. 6. Tespit edilen zafiyetlerin açıklamaları kısa, akademik ve teknik bir dille yazılmalıdır.
Rapor en fazla 1 sayfa olmak zorunda değildir; ancak anlaşılır, düzenli ve profesyonel olmalıdır.
Son teslim süresi instrüktör tarafından bildirilen saat/dakika itibarıyla kesin olup geç teslim kabul
edilmez.
7. Sınıf içi yarışma formatında olacaktır:
o İlk 10 doğru tespiti yapan öğrenci +10 bonus puan alacaktır.
o Yanlış, geçersiz veya tekrar eden bulgular elenecektir.
5. İpuçları
• Kodda obfuske edilmiş (gizlenmiş) MD5, eval, exec, pickle, subprocess gibi yapılar bulunmaktadır.
• Bazı zafiyetler doğrudan fonksiyon içinde, bazıları ise dolaylı zincirler (A fonksiyonu → B
fonksiyonu → shell) üzerinden gerçekleşmektedir.
• Bandit tüm bu zincirleri tek başına çözümlemeyebilir; ancak bulguları anlamlandırmak sizin
görevinizdir.
6. Başarı Kriteri
Laboratuvar sonunda öğrenci:
• Bandit aracını profesyonel biçimde çalıştırabilmeli,
• Çıktıları okuyabilmeli, sınıflandırabilmeli,
• Kapsamlı bir zafiyet analizi raporu üretebilmeli,
• Yazılım güvenliği ile ilgili temel prensipleri uygulayabilmelidir.
Guv yaz hafta 12 lab 1 Bandit Statik Kod Analizi – Örnek Çıktı Raporu
