import streamlit as st 
# preço das peças
st.title("Preço das peças para um computador🦅💵🖥️")
st.subheader("Monte seu PC e descubra o valor total 🔥")

# limite de preço
limite = st.number_input("Digite seu limite de preço💰")

# peças para montar um PC
processador = st.number_input("Valor do Processador👨‍💻")
placa_de_video = st.number_input("Valor da placa de video📽️")
placa_mãe = st.number_input("Valor da placa mãe🪧")
cooler = st.number_input("Valor do Cooler🌬️")
ram = st.number_input("Valor da Memória RAM💾")
fonte = st.number_input("Valor da Fonte🔋")
ssd = st.number_input("Valor do SSD💽")
gabinete = st.number_input("valor do gabinete🗄️")
teclado = st.number_input("valor do teclado⌨️")
munitor = st.number_input("valor do munitor📺")
mouse = st.number_input("valor do mouse🖱️")
fone = st.number_input("valor do fone🎧")

total = (processador + cooler + ram + fonte +
    ssd + gabinete + teclado +
    munitor + mouse + fone)

st.subheader(f"💰Valor total: R$ {total:.2f}")

if total > limite:
    st.error("⚠️ O valor passou do limite!")
else:
    st.success("✅ O valor está dentro do limite!")

st.write("🎉 Parabéns pelo seu PC! 🔥🖥️")

if limite - total <0:
    st.warning(f"⚠️ Você ultrapassou o limite em R$ {limite - total:.2f}!")
else:
    st.info(f"💡 Você ainda tem R$ {limite - total:.2f} para gastar!")