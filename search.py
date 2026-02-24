import time
import requests
import os
from googlesearch import search
from duckduckgo_search import DDGS
from colorama import Fore, Style, init
from fake_useragent import UserAgent

init(autoreset=True)
ua = UserAgent()

def get_free_proxy():
    """නොමිලේ ප්‍රොක්සි එකක් සොයා ගැනීම"""
    print(f"{Fore.MAGENTA}[*] අලුත් Proxy එකක් සොයමින්...")
    try:
        url = "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=5000&country=all&ssl=all&anonymity=all"
        response = requests.get(url, timeout=5)
        proxy_list = response.text.strip().split('\r\n')
        if proxy_list and len(proxy_list[0]) > 5:
            proxy_addr = f"http://{proxy_list[0]}"
            print(f"{Fore.CYAN}[+] Proxy Found: {proxy_addr}")
            return proxy_addr # මෙතන දැන් දෙන්නේ string එකක් විදිහට
    except:
        pass
    print(f"{Fore.RED}[!] Proxy සොයා ගැනීමට නොහැකි විය, සාමාන්‍ය IP එක භාවිතා කරයි.")
    return None

def master_deep_search(query):
    start_time = time.time()
    current_proxy = get_free_proxy()
    
    results_dict = {'WIKIPEDIA': [], 'GOOGLE': [], 'DUCKDUCKGO': [], 'REDDIT': [], 'TORRENT': []}

    print(f"\n{Fore.YELLOW}🔍 සෙවුම් පදය: {Fore.WHITE}{query}")
    print(f"{Fore.GREEN}{'='*60}\n")

    # 1. Google Direct
    print(f"{Fore.GREEN}[*] Scanning Google...")
    try:
        # Google වලට proxy නැතුව search කරමු (බොහෝවිට proxy එක්ක fail වෙන නිසා)
        for url in search(query, num_results=10, user_agent=ua.random):
            results_dict['GOOGLE'].append({'title': 'Google Result', 'link': url, 'desc': 'Found via Google.'})
    except:
        print(f"{Fore.RED}[!] Google Blocked!")

    # 2. DuckDuckGo & Others (මෙතන තමයි වැරදුණු තැන හැදුවේ)
    print(f"{Fore.WHITE}[*] Scanning DuckDuckGo & Specialized Sites...")
    try:
        # proxies= වෙනුවට proxy= ලෙස වෙනස් කළා
        with DDGS(proxy=current_proxy, timeout=20) as ddgs:
            # General
            for r in ddgs.text(query, max_results=10):
                results_dict['DUCKDUCKGO'].append({'title': r['title'], 'link': r['href'], 'desc': r['body']})
            # Reddit
            for r in ddgs.text(f"site:reddit.com {query}", max_results=5):
                results_dict['REDDIT'].append({'title': r['title'], 'link': r['href'], 'desc': r['body']})
            # Torrents
            for r in ddgs.text(f"site:thepiratebay.org OR site:1337x.to {query}", max_results=5):
                results_dict['TORRENT'].append({'title': r['title'], 'link': r['href'], 'desc': r['body']})
    except Exception as e:
        print(f"{Fore.RED}[!] DuckDuckGo Error: {e}")
        # Proxy එක නිසා නම් Error එක ආවේ, Proxy නැතුව ආයේ උත්සාහ කරනවා
        if current_proxy:
            print(f"{Fore.YELLOW}[*] Retrying without proxy...")
            try:
                with DDGS(timeout=20) as ddgs_no_proxy:
                    for r in ddgs_no_proxy.text(query, max_results=10):
                        results_dict['DUCKDUCKGO'].append({'title': r['title'], 'link': r['href'], 'desc': r['body']})
            except: pass

    end_time = time.time()
    return results_dict, round(end_time - start_time, 2)

def save_report(query, data, duration):
    # ඉතිරි save කරන කොටස කලින් වගේමයි...
    filename = f"Search_{query.replace(' ', '_')[:20]}.txt"
    found_any = False
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"SEARCH REPORT: {query}\n\n")
        for section, results in data.items():
            if results:
                found_any = True
                f.write(f"--- {section} ---\n")
                for item in results:
                    f.write(f"L: {item['link']}\n")
                f.write("\n")
    
    if found_any:
        print(f"{Fore.GREEN}✅ Results සොයාගත්තා! File එක බලන්න: {filename}")
    else:
        print(f"{Fore.RED}❌ කිසිම result එකක් හමුවුණේ නැහැ. කරුණාකර නැවත උත්සාහ කරන්න.")

if __name__ == "__main__":
    keyword = input("Keyword: ")
    if keyword:
        data, duration = master_deep_search(keyword)
        save_report(keyword, data, duration)