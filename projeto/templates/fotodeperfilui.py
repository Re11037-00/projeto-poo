
import streamlit as st
from service import Service


class FotoDePerfilUI:

    @staticmethod
    def main(tipo, id_usuario):
        st.subheader("Foto de perfil")

        imagem_atual = Service.foto_listar(tipo, id_usuario)

        if imagem_atual:
            st.image(imagem_atual, width=150)
        else:
            st.write("Você ainda não possui uma foto de perfil.")

        imagem = st.file_uploader(
            "Escolha uma nova foto",
            type=["png", "jpg", "jpeg"]
        )

        if imagem is not None:
            st.image(imagem, width=150, caption="Prévia da nova foto")

            if st.button("Salvar foto"):
                Service.foto_salvar(tipo, id_usuario, imagem.getvalue())
                st.success("Foto de perfil atualizada!")
                st.rerun()
