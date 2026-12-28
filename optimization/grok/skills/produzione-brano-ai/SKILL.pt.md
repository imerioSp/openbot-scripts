---
name: "Produção de faixa AI"
description: "Usa-a para cada nova canção AI a produzir: tradução de uma faixa com uma ferramenta de cover, ou faixa instrumental gerada, usando os script partilhados (incluindo transcribe_audio.pt.py) até ao master, vídeo longo, Short, pack SEO e entrega num arquivo cloud. Nunca publica nada."
---
# Produção de faixa AI (da solicitação à entrega)

## Regras fixas
- Nunca publiques nada, em nenhuma plataforma. A publicação é gerida pelo agente das redes sociais, que pede sempre o ok ao utilizador.
- Traduções de faixas de outrem: nada de Content ID e nada de distribuidor digital sem a permissão da editora. Publicação apenas onde for permitido, com os credits completos do original e a nota "adaptação não oficial gerada com AI".
- Faixas inspiradas em jogos, filmes ou marcas: nenhum áudio ou sample original, nenhum logo ou marca na gráfica, título original. O nome da marca vai só nas tags e na descrição, com a nota "fan-made tribute, not affiliated".
- Nunca imprimas as chaves API.
- Escolhe o motor com as configurações predefinidas do projeto. Pergunta ao utilizador apenas se a solicitação não diz qual usar e não é claro pelos defaults.
- Se a ideia chegar já decidida (idioma, motor, voz ou instrumental), não repitas as perguntas.
- Para atividades repetitivas (mastering, transcrição, lyric video, medições audio) usa primeiro os script partilhados e segue o skill dos script Python partilhados em vez de reescrever script do zero para cada faixa.

## 1. Texto e estilo
- Tradução: pesquisa estrutura, BPM, tonalidade, autores, editores e link oficial do original. Escreve um texto cantável que respeite sílabas e estrutura, com os tags de secção e as palavras-chave do gancho deixados na língua original se soarem melhor. Não copies o texto original completo.
- Escreve um prompt de estilo curto, mais uma linha de elementos a excluir.
- Guarda o texto em UTF-8 tanto como .txt como página .html com meta charset utf-8 e uma textarea, da qual o browser copia o texto sem estragar os acentos. Não uses um servidor local que não declare UTF-8.
- Instrumental: basta o prompt de estilo (BPM, instrumentos, mood), sem texto.

## 2. Geração
- Cover: se for preciso o original, o utilizador carrega-o primeiro na sua conta da ferramenta de geração. Cola texto, estilo, exclusões e título. Antes de gerar verifica se os acentos estão corretos. Cria uma só vez, não transfiras nada e reporta as ligações e as durações das variantes.
- Faz o utilizador escolher a variante. Depois transfere só essa, em WAV e não em MP3, se as transferências do plano forem limitadas: verifica quantas restam.
- Geração instrumental via API: usa a pipeline configurada pelo utilizador. Verifica o instrumental com `musica/transcribe_audio.pt.py` para excluir vozes.
- Fecha eventuais servidores locais arrancados para o browser.

## 3. Mastering, vídeo, SEO e entrega
- Mastering: usa `musica/master_audio.pt.py` para levar o áudio a -12 LUFS com limitador brickwall, true peak a -1 dBTP e WAV PCM 24 bits (`--input`, `--output`, `--target-lufs`, `--ceiling`, `--report`, `--measure-only`). Antes de passar o áudio a AAC 320k baixa o ceiling do limitador para cerca de -2 dBTP, assim o MP4 final fica abaixo de -1 dBTP.
- Transcrição: usa `musica/transcribe_audio.pt.py` (`--input`, `--output`, `--srt`, `--txt`, `--language`, `--lyrics-file`) para obter os timestamps por palavra, o ficheiro SRT e o texto sincronizado com o que é realmente cantado. Quando `GROQ_API_KEY` estiver configurada, prefere `--backend groq`, mantendo o backend local como fallback.
- Vídeo 1920x1080 e Short 9:16: usa `musica/render_lyric_video.pt.py` (`--audio`, `--lyrics`, `--image`, `--output`, `--format 16:9` para o vídeo longo e `--format 9:16 --start ... --end ...` para o Short de 15-25 segundos no gancho, mais `--title`). Para o instrumental, cover animada. Nada de rostos de pessoas reais nem logos. Prepara também a miniatura.
- Pack SEO na língua do vídeo: 3 títulos, descrição com credits e nota sobre os direitos, cerca de 15 tags, hashtags, título do Short e playlist.
- Mede os MP4 finais (LUFS, true peak, duração e resolução).
- Carrega tudo numa subpasta dedicada à faixa no arquivo cloud do projeto.
- Reporta as ligações, as medições, o título proposto e os versos incertos.

## 4. Entrega
- Uma só mensagem final ao utilizador com as ligações, as medições e os versos a reouvir.
- Passa os caminhos locais e as ligações ao agente das redes sociais para a antevisão, lembrando-lhe que é preciso o ok explícito do utilizador antes de publicar.

## Poupança
- Não replanes: segue estes passos.
- Reutiliza os script partilhados; se tiveres de adicionar uma opção ou um novo script reutilizável, versioná-lo lá seguindo o skill dos script Python partilhados.
- Delega apenas as passagens longas (texto, geração, vídeo) e reúne o trabalho em poucos agentes.
- Não transfiras ficheiros só para os comparar no chat: manda as ligações.
