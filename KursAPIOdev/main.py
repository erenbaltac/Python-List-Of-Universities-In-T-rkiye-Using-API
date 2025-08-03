import streamlit as st
import requests
import random

st.title("Turkıyedekı Unıversıtelerı burada gorebılırsınız")
submit = st.button("goster")

if submit:
    url = "http://universities.hipolabs.com/search?country=Turkey"
    cevap = requests.get(url)
    if cevap.status_code==200:
        data = cevap.json()
        for i in data:
            RandomCol2 = random.randint(0, 255)
            RandomCol3 = random.randint(0, 255)
            Uni_Name = i["name"]
            Web_Name = i["web_pages"][0]
            st.markdown(f"<h2 style='text-align:center;color:rgb(255,{RandomCol2},{RandomCol3})'>{Uni_Name}</h2>",unsafe_allow_html=True)
            st.write(f"Web sayfası: {Web_Name}")
            st.markdown(f"<hr>", unsafe_allow_html=True)
            with open("Universiteler.txt","w",encoding="utf-8") as dosya:
                dosya.write("ÜNİVERSİTELERİN WEB SAYFALARINI BURADA BULABİLİRSİNİZ"+"\n"*2)

                for i2 in data:
                   dosya.write(i2["name"] + " | " + i2["web_pages"][0] + "\n" + "-"*70 +"\n")

    else:
        st.error("Siteye Baglanamadık! lutfen daha sonra tekrar deneyınız")