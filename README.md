# Solar Fox

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-2D-4C9A2A)
![Plataforma](https://img.shields.io/badge/Plataforma-Windows-0078D4)
![Projeto](https://img.shields.io/badge/Projeto-Acad%C3%AAmico-555555)

Recriação do clássico arcade **Solar Fox**, desenvolvida em Python com Pygame como projeto acadêmico do Curso Superior de Tecnologia em Jogos Digitais do Instituto Federal do Rio de Janeiro (IFRJ).

O projeto busca reproduzir as principais mecânicas do jogo original, preservando sua estética retrô e explorando os fundamentos da programação de jogos 2D.

<!-- Para exibir um GIF da gameplay, salve o arquivo em docs/gameplay.gif e remova os delimitadores deste comentário:
## Gameplay

![Gameplay de Solar Fox](docs/gameplay.gif)
-->

## Sobre o jogo

O jogador controla uma nave espacial e deve coletar todas as células de energia espalhadas pelo cenário, desviando dos disparos dos inimigos posicionados nas extremidades superior e inferior da tela.

Cada célula coletada acrescenta 100 pontos à pontuação. A partida termina com a vitória ao coletar todas as células ou com o Game Over quando todas as vidas são perdidas.

### Características

- Movimentação da nave em quatro direções.
- Inimigos com movimentação horizontal e disparos automáticos.
- Células de energia animadas e sistema de pontuação.
- Sistema de três vidas e proteção temporária após ser atingido.
- Efeitos sonoros e visuais de impacto.
- Tela inicial com mensagem piscante, aguardando o comando do jogador.
- Estados de vitória, Game Over e reinício da partida.

## Controles

| Tecla | Ação |
| :---: | --- |
| ↑ | Mover para cima |
| ↓ | Mover para baixo |
| ← | Mover para a esquerda |
| → | Mover para a direita |
| Enter | Iniciar ou reiniciar a partida |

## Download e execução

### Executável para Windows

A versão compilada do jogo utiliza o PyInstaller e pode ser executada no Windows sem a necessidade de instalar o Python ou o Pygame.

Quando o executável estiver publicado, ele poderá ser encontrado na seção **Releases** deste repositório. Basta baixar o arquivo `SolarFox.exe` e executá-lo.

<!-- Após publicar a release, substitua o parágrafo acima por um link direto para a página de Releases ou para o executável. -->

### Execução pelo código-fonte

**Requisitos:** Python e Pygame. O projeto foi testado com Python 3.12.10.

1. Clone ou baixe o repositório e abra a pasta do projeto no terminal.
2. Crie um ambiente virtual:

   ```powershell
   python -m venv .venv
   ```

3. Ative o ambiente virtual no Windows (PowerShell):

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

4. Instale as dependências:

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Execute o jogo:

   ```powershell
   python main.py
   ```

### Compilação do executável

Com as dependências instaladas e o ambiente virtual ativo, execute:

```powershell
python -m pip install pyinstaller
python -m PyInstaller --noconfirm SolarFox.spec
```

O executável será gerado na pasta `dist/`.

## Estrutura do projeto

```text
SolarFox/
├── assets/
│   ├── images/         # Sprites e imagens do jogo
│   └── sounds/         # Efeitos sonoros
├── game/
│   ├── __init__.py
│   ├── celula.py       # Células de energia
│   ├── disparo.py      # Projéteis dos inimigos
│   ├── inimigo.py      # Comportamento dos inimigos
│   └── jogador.py      # Movimentação da nave
├── main.py             # Loop principal e estados do jogo
├── requirements.txt    # Dependências
├── SolarFox.spec       # Configuração do PyInstaller
├── .gitignore          # Arquivos ignorados pelo Git
└── README.md           # Documentação do projeto
```

## Tecnologias utilizadas

- **Python** — linguagem de programação.
- **Pygame** — renderização 2D, entrada do jogador, colisões e áudio.
- **PyInstaller** — geração do executável para Windows.
- **Git e GitHub** — controle de versão e distribuição do projeto.

## Gameplay

![Gameplay de Solar Fox](docs/gameplay.gif)

## Autor

**Leonardo Davi Santos**  
Desenvolvimento e implementação do projeto acadêmico.

## Contexto acadêmico

Projeto desenvolvido como atividade da disciplina **Programação de Jogos 2D**, com foco na aplicação prática dos seguintes conceitos:

- Programação orientada a objetos e modularização do código.
- Estruturas condicionais, listas e laços de repetição.
- Loop de jogo, eventos e controle de estados.
- Detecção de colisões, animação de sprites e reprodução de áudio.

**Instituição:** Instituto Federal do Rio de Janeiro (IFRJ) — Campus Engenheiro Paulo de Frontin  
**Curso:** Tecnologia em Jogos Digitais  
**Período:** 1º período  
**Ano:** 2026

## Referência e créditos

Este projeto é uma recriação não oficial de **Solar Fox**, arcade originalmente lançado pela Bally Midway em 1981, desenvolvida para fins educacionais, sem vínculo com os detentores do jogo original.

Os direitos sobre o jogo original, suas marcas e eventuais recursos de terceiros pertencem aos respectivos titulares. A origem e as permissões de uso dos sprites e efeitos sonoros devem ser verificadas antes de sua distribuição pública.

Aviso legal — Disclaimer

Este projeto é uma recriação não oficial de Solar Fox, desenvolvida exclusivamente para fins acadêmicos, educacionais e de portfólio, sem finalidade comercial.

O desenvolvimento desta implementação em Python e Pygame é de autoria de Leonardo Davi Santos (@leodavi3d).

Os direitos sobre o jogo original, suas marcas e seus respectivos recursos protegidos pertencem aos seus legítimos titulares.

Este projeto não possui vínculo, patrocínio, autorização ou endosso dos detentores dos direitos do jogo original.

<!-- Acrescente aqui os créditos específicos dos sprites e sons, incluindo links e licenças, quando identificados. -->
Créditos extras: sprites e sons retirados do próprio jogo Solar Fox da Atari.
