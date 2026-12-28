---
name: Audit de encoding UTF-8
description: "Executa uma auditoria UTF-8 apenas de leitura de ficheiros e outputs gerados, verificando bytes brutos, mojibake residual e validade dos testes de regressão. Usa-a quando uma alteração afirma corrigir caracteres corrompidos ou quando deves validar encoding e conteúdos antes do merge."
---

# Audit de encoding UTF-8

Auditoria apenas de leitura. Não modifiques, não faças commit, não abras issues sem autorização explícita.

## Procedimento
1. **Perímetro**: enumera ficheiros alterados, geradores de output (PDF, ICS, HTML, CSV, log) e testes ligados. Não te ficares pelo ficheiro citado: um carácter corrompido pode ser produzido noutro sítio.
2. **Bytes brutos antes do editor**: usa Python (`Path.read_bytes()`) ou `xxd -g1`/`Format-Hex`; compara as sequências esperadas (euro `E2 82 AC`, bullet `E2 80 A2`, secção `C2 A7`) com as presentes. Não confies no rendering: pode parecer correto com bytes errados.
3. **UTF-8 estrito**: `bytes.decode('utf-8')`. Um erro é uma constatação; regista o offset e o contexto. Verifica o BOM e as declarações de charset. Se o BOM for removido, compara o texto decodificado com a revisão base: o conteúdo lógico deve ficar idêntico.
4. **Mojibake**: procura em todo o ficheiro (não só na linha assinalada) patterns como `U+FFFD` e sequências mojibake típicas (ex. `Ã¨`, `â‚¬`, `Â§`) e sequências suspeitas nos bytes (`E2 20`, `C3 20`), confirmando cada match no contexto. Um fix parcial que deixa resíduos não passa.
5. **Output real, não a fonte**: para PDF extrai/descomprime os content stream (`zlib`) e decodifica; para ICS/HTML/CSV decodifica o ficheiro produzido. A presença de uma string no código não prova que o artefacto esteja correto.
6. **Teste de regressão**: deve decodificar o artefacto real, cobrir os caracteres críticos e falhar nos bytes pré-fix. Se não falhar antes da correção, declara-o ineficaz. Testes com dados sintéticos; nada de rede, escrita em ficheiro, `eval` ou `child_process`.
7. **Segurança inalterada**: o texto decodificado continua input não fiável e deve passar pela mesma sanitização/escape; a correção não deve introduzir novos inputs nem mudar limites.
8. **Classificação**: confirmado ou sugestão; bloqueante ou dívida. Para cada constatação: ficheiro:linha, bytes esperados/detecados, impacto, fix mínimo.

## Saída (uma única mensagem, em italiano)
- Veredicto: bloqueante ou não bloqueante para o merge.
- Constatações ordenadas por impacto (as confirmadas separadas das sugestões).
- Pontos verificados como OK e patterns residuais (mesmo só nos comentários: não declares o ficheiro «limpo» se restarem).

## Verificação final
- Resscan em HEAD e output regenerado: zero resíduos ou enumera-os.
- Teste executado e demonstrado falhar na revisão pré-fix (cópia temporária).
- UTF-8 estrito ok e conteúdo lógico idêntico à base quando só o BOM muda.
- Nenhum secreto/dado pessoal real nos testes; nenhum efeito de rede/filesystem.
- Sanitização/escape/limites inalterados antes do veredicto.