import streamlit as st
from groq import Groq

st.title("Intelligens Tanulási Asszisztens")

api_key = st.sidebar.text_input("Groq API kulcs:", type="password")

st.sidebar.header("MI Paraméterek")
temperature = st.sidebar.slider("Hőmérséklet (Kreativitás)", 0.0, 1.0, 0.2)
max_tokens = st.sidebar.slider("Maximális hossz (Tokens)", 500, 2500, 1500)

tananyag = st.text_area("Illeszd be ide a tananyag szövegét:", height=200)

if st.button("Tananyag Feldolgozása"):
    if not api_key:
        st.error("Kérlek, add meg a Groq API kulcsot az oldalsávon!")
    elif not tananyag.strip():
        st.warning("A szövegmező üres. Kérlek, illessz be egy tananyagot!")
    else:
        with st.spinner("A tananyag elemzése folyamatban..."):
            try:
                client = Groq(api_key=api_key)

                st.write("### 1. Lépés: Elemzés és összefoglalás")
                system_prompt_1 = "Te egy precíz egyetemi professzor vagy, aki a diákok számára készít érthető jegyzeteket."
                user_prompt_1 = f"""Kérlek, elemezd a következő tananyagot lépésről lépésre gondolkodva:
                1. Lépés: Emeld ki a 3-5 legfontosabb kulcsszót.
                2. Lépés: Határozd meg a szöveg fő üzenetét 1 mondatban.
                3. Lépés: Végül írj egy 3-4 mondatos, könnyen érthető összefoglalót.

                Tananyag:
                {tananyag}
                """

                response_1 = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=[
                        {"role": "system", "content": system_prompt_1},
                        {"role": "user", "content": user_prompt_1}
                    ],
                    temperature=temperature,
                    max_tokens=max_tokens
                )

                osszefoglalo = response_1.choices[0].message.content
                st.info(osszefoglalo)

                st.write("### 2. Lépés: Gyakorló Kvíz")
                system_prompt_2 = "Te egy szigorú, de igazságos vizsgáztató vagy."
                user_prompt_2 = f"""Készíts egy 3 kérdésből álló feleletválasztós kvízt (A, B, C opciókkal) a következő összefoglaló alapján.

                Íme néhány példa a megfelelő formátumra:
                Kérdés: Mi Magyarország fővárosa?
                A) Bécs
                B) Budapest
                C) Pozsony
                Helyes válasz: B

                Kérdés: Melyik bolygó a Naprendszer harmadik bolygója?
                A) Mars
                B) Vénusz
                C) Föld
                Helyes válasz: C

                Most te jössz! A kvízt ez alapján az összefoglaló alapján készítsd el:
                {osszefoglalo}
                """

                response_2 = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=[
                        {"role": "system", "content": system_prompt_2},
                        {"role": "user", "content": user_prompt_2}
                    ],
                    temperature=temperature + 0.2, 
                    max_tokens=max_tokens
                )

                kviz = response_2.choices[0].message.content
                st.success("Kvíz generálása sikeres!")
                st.write(kviz)

            except Exception as e:
                st.error(f"Hiba történt az API hívás során: {e}")