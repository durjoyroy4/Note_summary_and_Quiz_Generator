import streamlit as st
from api_calling import note_generator,audio_generator,quiz_generator

from PIL import Image

st.title("Note summary and Quiz Generator")

st.write("Uploads upto 3 images to Generate Note summary and Quizzes")

st.divider()


with st.sidebar:
    st.header("Controls")

    #image
    images = st.file_uploader(
        "upload the photos of your note",
        type = ['jpg','jpeg','png'],
        accept_multiple_files = True

    )

    # pil_images = Image.open(images)     
    pil_images = []
    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)



    if pil_images:
        if len(pil_images)>3:
            st.error("Upload at max three images")

        else:
            st.subheader("Uploaded Images")
            col = st.columns(len(pil_images))
            for i,img in enumerate(pil_images):
                with col[i]:
                    st.image(img)

    #difficulties
    selected_option = st.selectbox(
        "Enter the difficulties level",
        ("Easy","Medium","Hard"),
        index = None

    )  
    # if selected_option:
    #     st.markdown(f"You selected **{selected_option}** as difficulty of your quiz")
    # else:
    #     st.error("You must select an option")

    pressed = st.button("Click the button to initiate AI",type = "primary")


if pressed:
    if not images:
        st.error("Image not uploaded")

    if not selected_option:
        st.error("Difficulties not selected")
    
    if images and selected_option:

        #note

        with st.container(border = True):
            st.subheader("Your note")
            with st.spinner("Ai is writing note for you"):
                generated_notes = note_generator(pil_images)
                st.markdown(generated_notes)

        #Audio transcript
        with st.container(border = True):

            with st.spinner("Ai developing voice for you"):

                generated_notes  = generated_notes.replace("#","")
                generated_notes  = generated_notes.replace("*","")
                generated_notes  = generated_notes.replace("-","")
                st.subheader("Audion Transcription")
                audio_transcript = audio_generator(generated_notes)
                st.audio(audio_transcript)
            
        #quiz
        with st.container(border = True):
            st.subheader(f"Quiz ({selected_option}Difficulties) ")
            with st.spinner("AI is generating quiz"):
                quizzes = quiz_generator(pil_images,selected_option)
                st.text(quizzes)


            