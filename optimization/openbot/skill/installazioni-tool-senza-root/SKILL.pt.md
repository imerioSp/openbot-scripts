---
name: Instalação de ferramentas sem root
description: Instala ferramentas e pacotes num servidor sem root usando micromamba
  no espaço de utilizador e wrappers numa diretória já no PATH. Usa-a quando o sudo
  falta ou não está disponível e são necessárias ferramentas como poppler, qpdf,
  ghostscript, zip, Java ou epubcheck.
---

## Procedimento

1. **Confere os privilégios.** Executa `id -u` e `command -v sudo`. Se não és root e o `sudo` falta ou não funciona, prossegue apenas no espaço de utilizador. Regra: não proponhas nem tentes `sudo apt install` quando não existe sudo, porque falha e faz perder tempo.

2. **Escolhe os diretórios de destino.** Mantém os ambientes numa diretória dedicada (ex. `/data/tools`) e os binários expostos numa diretória já no `PATH` (ex. `/data/.local/bin`). Confere com `echo "$PATH"` e cria as diretórias em falta com `mkdir -p`. Regra: não uses `export PATH=...` numa sessão, porque não sobrevive à sessão seguinte.

3. **Instala ou reutiliza o micromamba.** Se não houver, descarrega o binário estático (`curl -Ls https://micro.mamba.pm/api/micromamba/linux-64/latest | tar -xvj bin/micromamba`) e coloca-o em `/data/.local/bin`, ficando acessível sem ativação. Regra: o micromamba não requer root, ao contrário do apt.

4. **Cria um ambiente por família de ferramentas.** Exemplo: `micromamba create -p /data/tools/pdfenv -c conda-forge poppler qpdf ghostscript zip openjdk -y`. Regra: não instales no base, porque um pacote partido compromete todos os outros.

5. **Expõe os comandos.** Para cada binário necessário, cria um wrapper ou um symlink em `/data/.local/bin` que aponte para o executável do ambiente (ex. via `micromamba run -p /data/tools/pdfenv <cmd>` ou caminho absoluto). Regra: nos wrappers define as variáveis necessárias (ex. `JAVA_HOME`), porque as ferramentas standalone muitas vezes não encontram o interpretador.

6. **Gere as ferramentas standalone.** Para programas distribuídos como arquivo (ex. epubcheck): descomprime sob `/data/tools/<nome>` e cria um wrapper em `/data/.local/bin` que invoque o script ou o jar com o interpretador do ambiente. Regra: não copies só o jar, porque perde as bibliotecas de suporte que estão ao lado.

7. **Verifica cada ferramenta antes de declarar a instalação.** Executa a opção de versão própria de cada uma (`--version`, `-v`, `-version`). Regra: captura também o stderr e confere o código de saída, porque muitas ferramentas imprimem a versão no stderr ou saem com código não nulo.

8. **Faz um teste funcional mínimo.** Ex. `pdfinfo` num PDF, `qpdf --check`, `gs -v`, `zip -v`, `epubcheck` num EPUB válido. Regra: a simples presença do binário não prova que as bibliotecas partilhadas estejam resolvidas.

9. **Documenta.** Anota no `AGENTS.md` ou num README os caminhos do ambiente, os wrappers criados e o comando de verificação, para que as sessões seguintes não repitam a descoberta.

## Formato do resultado

- Responde em italiano, conciso.
- Antes de cada modificação explica numa linha o que farás.
- Lista as ferramentas instaladas com caminho e versão verificada.
- Sinaliza o que falta ou o que exige de qualquer forma uma ação de sistema, sem pedir instalações de sistema.
- Não mostres chaves, tokens ou segredos.

## Verificação final

- `command -v <ferramenta>` resolve em `/data/.local/bin`.
- `<ferramenta> --version` (ou a opção equivalente) devolve a versão esperada.
- Um comando real representativo funciona (ex. gerar ou validar um ficheiro).
- Repetindo os comandos numa nova shell a ferramenta continua acessível, sinal de que o PATH persistente e os wrappers estão corretos.