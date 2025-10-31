import streamlit as st
st.title("💾 Download that captured image")
st.write("You can download the image you captured using the button below.")     
img = st.camera_input("Take a picture")
if img:
    h=open("captured_image.png","rb")
    v=img.read()
    st.download_button(
        label="Download image",
        data=v,
        file_name="captured_image.png",
        mime="image/png"
    )