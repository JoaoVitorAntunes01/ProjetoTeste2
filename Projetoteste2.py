import streamlit as st
import json


# Aluno
def carregar_alunos():
try:
with open("alunos.json", "r") as arquivo:
st.session_state.alunos = json.load(arquivo)
except (FileNotFoundError, json.JSONDecodeError):
st.session_state.alunos = {}


def salvar_alunos():
with open("alunos.json", "w") as arquivo:
json.dump(st.session_state.alunos, arquivo, indent=4)


# Turma
def carregar_turmas():
try:
with open("turmas.json", "r") as arquivo:
st.session_state.turmas = json.load(arquivo)
except (FileNotFoundError, json.JSONDecodeError):
st.session_state.turmas = {}


def salvar_turmas():
with open("turmas.json", "w") as arquivo:
json.dump(st.session_state.turmas, arquivo, indent=4)


# Visual do Streamlit
st.title("Gerenciamento de Alunos e Notas")


# Inicializa estado da sessão
if 'alunos' not in st.session_state:
carregar_alunos()


if 'turmas' not in st.session_state:
carregar_turmas()


# Menu principal
tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs(["Cadastro de Alunos", "Cadastro de Turmas", "Lista de Alunos", "Lista de Turmas", "Análise de Média", "Ánalise de Alunos", "Cancelamento"])


with tab1:
st.header("🧑‍🎓 Cadastre um Aluno")
nome = st.text_input("Nome Aluno:")
idade = st.number_input("Idade:", min_value=0, step=1)
email = st.text_input("Email:")
telefone = st.text_input("Telefone:")


# Para facilitar, turma vira um selectbox com turmas existentes
turma = st.selectbox("Turma:", options=list(st.session_state.turmas.keys()) if st.session_state.turmas else ["Nenhuma turma cadastrada"])


materia = st.text_input("Matéria:")
notas = st.number_input("Notas:", min_value=0.0, max_value=10.0, step=0.1)


if st.button("Cadastrar Aluno"):
if nome.strip() and turma != "Nenhuma turma cadastrada":
st.session_state.alunos[nome] = {
"nome": nome,
"idade": idade,
"email": email,
"telefone": telefone,
"turma": turma,
"materia": materia,
"notas": notas
}
salvar_alunos()
st.success("Cadastro finalizado com sucesso!")
else:
st.error("Preencha os campos corretamente!")


with tab2:
st.header("🏫 Cadastre uma turma")
id_turma = st.text_input("Código da Turma:")
nome_turma = st.text_input("Nome da Turma:")
turno = st.text_input("Turno:")
ano_letivo = st.text_input("Ano Letivo:")
nome_professor = st.text_input("Nome do Professor:")


if st.button("Cadastrar Turma"):
if nome_turma.strip():
st.session_state.turmas[nome_turma] = {
"id": id_turma,
"nome da turma": nome_turma,
"turno": turno,
"ano letivo": ano_letivo,
"nome do professor": nome_professor
}
salvar_turmas()
st.success("Cadastro Finalizado com sucesso!")
else:
st.error("Preencha os campos corretamente!")


with tab3:
st.header("📝 Lista de Alunos")
if not st.session_state.alunos:
st.info("Não existe nenhum aluno cadastrado!")
else:
for chave, dados in st.session_state.alunos.items():
st.subheader(f"Nome: {dados.get('nome', '')}")
st.write(f"Turma: {dados.get('turma', '')}")
st.write(f"Idade: {dados.get('idade', '')}")
st.write(f"Email: {dados.get('email', '')}")
st.write(f"Telefone: {dados.get('telefone', '')}")
st.write(f"Matéria: {dados.get('materia', '')}")
st.write(f"Notas: {dados.get('notas', '')}")
st.markdown("---")


with tab4:
st.header("🏫 Lista de Turmas")
if not st.session_state.turmas:
st.info("Não existe nenhuma turma cadastrada!")
else:
for chave, dados in st.session_state.turmas.items():
st.subheader(f"Nome da Turma: {dados.get('nome da turma', '')}")
st.write(f"Código: {dados.get('id', '')}")
st.write(f"Turno: {dados.get('turno', '')}")
st.write(f"Ano Letivo: {dados.get('ano letivo', '')}")
st.write(f"Professor: {dados.get('nome do professor', '')}")
st.markdown("---")

with tab5:
st.header("📈 Análise de Média")

if not st.session_state.alunos:
st.info("Nenhum aluno cadastrado.")
else:
notas = [dados["notas"] for dados in st.session_state.alunos.values()]
media = sum(notas) / len(notas) if notas else 0
maior_nota = max(notas)
menor_nota = min(notas)

# Aluno(s) com maior e menor nota
alunos_maior = [nome for nome, dados in st.session_state.alunos.items() if dados["notas"] == maior_nota]
alunos_menor = [nome for nome, dados in st.session_state.alunos.items() if dados["notas"] == menor_nota]

st.write(f"✅ **Média geral das notas:** {media:.2f}")
st.write(f"🏅 **Maior nota:** {maior_nota} - Aluno(s): {', '.join(alunos_maior)}")
st.write(f"⚠️ **Menor nota:** {menor_nota} - Aluno(s): {', '.join(alunos_menor)}")
st.write(f"📚 **Total de alunos analisados:** {len(notas)}")



with tab6:
st.header("📊 Análise de Alunos")

if not st.session_state.alunos:
st.info("Nenhum aluno cadastrado.")
else:
alunos_por_turma = {}
for dados in st.session_state.alunos.values():
turma = dados["turma"]
alunos_por_turma[turma] = alunos_por_turma.get(turma, 0) + 1

total_turmas = len(alunos_por_turma)
total_alunos = len(st.session_state.alunos)

st.write(f"👥 **Total de alunos cadastrados:** {total_alunos}")
st.write(f"🏫 **Total de turmas com alunos:** {total_turmas}")
st.markdown("---")
for turma, quantidade in alunos_por_turma.items():
st.write(f"📌 Turma **{turma}** possui **{quantidade}** aluno(s)")


with tab7:
st.header("❌ Cancelar Alunos ou Turmas")

opcao_cancelamento = st.radio("Você deseja cancelar:", ["Aluno", "Turma"])

if opcao_cancelamento == "Aluno":
if not st.session_state.alunos:
st.info("Nenhum aluno cadastrado.")
else:
aluno_para_cancelar = st.selectbox("Selecione o aluno:", list(st.session_state.alunos.keys()))
if st.button("Cancelar Aluno"):
del st.session_state.alunos[aluno_para_cancelar]
salvar_alunos()
st.success(f"Aluno '{aluno_para_cancelar}' cancelado com sucesso.")

elif opcao_cancelamento == "Turma":
if not st.session_state.turmas:
st.info("Nenhuma turma cadastrada.")
else:
turma_para_cancelar = st.selectbox("Selecione a turma:", list(st.session_state.turmas.keys()))
if st.button("Cancelar Turma"):
# Também remove alunos da turma cancelada
alunos_removidos = [nome for nome, dados in st.session_state.alunos.items() if dados["turma"] == turma_para_cancelar]
st.session_state.alunos = {nome: dados for nome, dados in st.session_state.alunos.items() if dados["turma"] != turma_para_cancelar}
salvar_alunos()

del st.session_state.turmas[turma_para_cancelar]
salvar_turmas()
st.success(f"Turma '{turma_para_cancelar}' e {len(alunos_removidos)} aluno(s) removidos.")