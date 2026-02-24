🖼️ Web Image & CSS Asset Scraper
ඕනෑම වෙබ් අඩවියක ඇති පින්තූර (Images) සහ CSS ගොනු තුළ ඇති පසුබිම් රූප (Background Images) ඉතා වේගයෙන් ඩවුන්ලෝඩ් කරගැනීම සඳහා නිර්මාණය කළ පයිතන් මෙවලමකි.

✨ Features
HTML Image Extraction: වෙබ් පිටුවේ ඇති සියලුම <img> ටැග් හඳුනාගෙන පින්තූර ලබා ගනී.

Deep CSS Parsing: වෙබ් අඩවියට සම්බන්ධ කර ඇති සියලුම CSS ෆයිල් පරීක්ෂා කර, ඒවායේ ඇති background-image: url() ලින්ක් සොයා ගනී.

Absolute URL Conversion: සාපේක්ෂ ලින්ක් (Relative paths) ස්වයංක්‍රීයව සම්පූර්ණ යුනිවර්සල් ලින්ක් (Absolute URLs) බවට පත් කරයි.

Auto-Organization: ඩවුන්ලෝඩ් කරන සියලුම පින්තූර images/ නමැති ෆෝල්ඩරයක් තුළ පිළිවෙළකට සුරකියි.

🛠 Tech Stack
Language: Python

Libraries: requests, BeautifulSoup4, cssutils

📦 Setup & Usage
අවශ්‍ය Libraries ස්ථාපනය කරන්න:

Bash
pip install requests beautifulsoup4 cssutils
ස්ක්‍රිප්ට් එක ක්‍රියාත්මක කරන්න:

Bash
python scraper.py
URL එක ලබා දෙන්න: ඔබට අවශ්‍ය වෙබ් අඩවියේ සම්පූර්ණ ලින්ක් එක (e.g., https://example.com) ඇතුළත් කරන්න.

📁 Output
ස්ක්‍රිප්ට් එක අවසානයේ සියලුම පින්තූර ව්‍යාපෘතිය ඇති ෆෝල්ඩරයේම images/ යන නාමයෙන් යුත් ෆෝල්ඩරයක සේව් වේ.

Developed by Dasun Ravihansa | 🆔 ORCID: 0009-0005-9257-514