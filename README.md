# Sistema-de-Login
Sistema de Login com CustomTkinter
Este é um projeto de interface gráfica (GUI) simples em Python utilizando a biblioteca CustomTkinter. O sistema simula uma tela de login moderna com validação de credenciais e transição para uma área restrita.

🚀 Funcionalidades
Interface Moderna: Utiliza o tema escuro (dark mode) nativo do CustomTkinter.

Visualização de Senha: Checkbox para alternar entre mostrar a senha ou ocultá-la com caracteres *.

Validação de Dados: Sistema de verificação de e-mail e senha.

Transição de Janelas: Após o login bem-sucedido, a janela principal é ocultada e uma nova janela de boas-vindas é aberta.

Feedback ao Usuário: Mensagens coloridas indicando sucesso ou erro nas credenciais.

🛠️ Tecnologias Utilizadas
Python (Linguagem principal)

CustomTkinter (Biblioteca para a interface gráfica moderna)

📋 Pré-requisitos
Antes de rodar o código, você precisa ter o Python instalado e instalar a biblioteca necessária via terminal/prompt de comando:

Bash
pip install customtkinter
🔐 Credenciais de Acesso
Para realizar o login com sucesso, utilize as seguintes informações:

E-mail: kawannteste2012@gmail.com

Senha: teste2012

📂 Estrutura do Código
O código está organizado em três partes principais:

Configuração Inicial: Define o tema visual e as dimensões da janela principal.

Funções de Lógica:

logar(): Captura os dados dos campos e valida as strings.

abrir_janela_principal(): Gerencia a criação da segunda tela e o fechamento da aplicação.

mostrar_senha(): Altera dinamicamente a propriedade show do campo de senha.

Interface (Widgets): Criação de labels, campos de entrada (Entry) e botões.

📸 Como Usar
Execute o script Python.

Digite o e-mail e a senha nos campos indicados.

Se desejar conferir a senha, marque a caixa "Mostrar senha".

Clique em ENTRAR. Se os dados estiverem corretos, o sistema o levará para a tela de boas-vindas após 1 segundo.
