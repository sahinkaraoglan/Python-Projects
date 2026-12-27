import requests

API_TOKEN = ""

BASE_URL= "https://api.themoviedb.org/3"

def film_bilgilerini_yazdir(populer_json, detay_json):
    filmler = populer_json.get("results", [])[:3]
    print("\n🎬 Popüler Filmler (İlk 3):")
    for film in filmler:
        print(f"  • {film.get('title')} (Puan: {film.get('vote_average')})")
        
    # 2. İlk Filmin Detay Bilgileri
    print(f"\n📌 İlk Filmin Detayları ({detay_json.get('title')}):")
    print(f"  • Süre   : {detay_json.get('runtime')} dk")
    print(f"  • Bütçe  : {detay_json.get('budget'):,} $")
    print(f"  • Türler : {', '.join([t['name'] for t in detay_json.get('genres', [])])}")
    print("=" * 60)

def fetch_with_classic_requests():
    headers = {
        "Authorization": f"Bearer {API_TOKEN}",
        "accept": "application/json"
    }

    url_pop = f"{BASE_URL}/movie/popular"
    params_pop = {"language":"tr-TR","page":1}
    response_pop = requests.get(url_pop, headers=headers, params=params_pop)
    populer_data = response_pop.json()

    ilk_film_id = populer_data["results"][0]["id"]
    url_detail = f"{BASE_URL}/movie/{ilk_film_id}"
    params_detail = {"language":"tr-TR"}
    res_detail = requests.get(url_detail, headers=headers, params=params_detail)
    detay_data = res_detail.json()

    film_bilgilerini_yazdir(populer_data, detay_data)

def fecth_with_session():
    with requests.Session() as session:
        session.headers.update({       
            "Authorization": f"Bearer {API_TOKEN}",
            "accept": "application/json"
        })

        session.params = {"language":"tr-TR","page":1}

        response_pop = session.get(f"{BASE_URL}/movie/popular", params={"page":1})
        populer_data = response_pop.json()

        ilk_film_id = populer_data["results"][0]["id"]
        res_detail = session.get(f"{BASE_URL}/movie/{ilk_film_id}")
        detay_data = res_detail.json()

        film_bilgilerini_yazdir(populer_data, detay_data)

if __name__ == "__main__":
    fetch_with_classic_requests()
    print("*" * 100)
    fecth_with_session()