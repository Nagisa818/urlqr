"""
#1
import qrcode
img = qrcode.make("https://www.kyoto-wu.ac.jp")
img.save("kyotowu.png")

#2
with open("kyotowu.png","wb") as f:
    img.save(f, format="PNG")
"""

#3
import streamlit as st
import qrcode
import io
st.title( "URLをQRCodeに変換" )
#変換したら入力をクリア
with st.form( key="url-input", clear_on_submit=True ):
    url = st.text_input("URL:")
    button = st.form_submit_button("変換")

#4
if url:
    img=qrcode.make(url)
# フ ァ イ ル の よ う に 見 せ る オ ブ ジ ェ ク ト BytesIO を 開 く
    with io.BytesIO() as f:
        img.save(f,format="PNG") # BytesIO に 書 き 出 す
        png = f.getvalue() # 実 体 を 代 入
    st.write(url) # URL を 表 示
    st.image(png) # 画 像 を 表 示
    st.download_button( "Download", data= png ,
                       file_name="urlqr.png" )