---
name: Extensão de disco LVM online
description: Estende online uma partição e um volume lógico LVM no Linux
  quando o disco tem espaço não alocado e o filesystem pode crescer sem
  reinicialização. Usa backup GPT, growpart, pvresize e lvextend com crescimento do
  filesystem, verificando VG/LV e espaço livre antes e depois.
---

# Extensão de disco LVM online

## Quando usá-la
Servidor Linux com disco cheio mas espaço não alocado após a última partição, com LVM e filesystem expansível online. Se o volume group tem espaço livre, salte a partição; se você não tem acesso root/sudo ou os dispositivos não estão visíveis, pare e peça acesso ao host.

## Procedimento
1. Verifique o contexto e o acesso.
   - Execute `df -hT`, `lsblk -f`, `findmnt /`, `pvs`, `vgs`, `lvs`.
   - Regra: anuncie em uma linha o alvo e a ação antes das modificações, porque evita erros em sistemas compartilhados.
   - Regra: confirme que o filesystem a crescer está montado e que o VG tem espaço livre; se tiver, use `lvextend -l +100%FREE -r <LV>` e salte os passos de partição, porque não é preciso mexer na tabela.
   - Regra: se `lvs` mostra duas linhas para o mesmo LV, pode ser um LV linear com mais segmentos; verifique com `lvdisplay` antes de tratá-lo como erro.
   - Regra: se você não é root/sudo ou `/dev/mapper` e os discos não estão visíveis, não prossiga: de um container você não pode modificar o host.
2. Backup e alinhamento GPT.
   - Se o disco for maior que a tabela salva, salve primeiro: `sfdisk -d /dev/<disk> > /root/<disk>-sfdisk-<timestamp>.txt`, `sgdisk --backup=/root/<disk>-gpt-<timestamp>.bin /dev/<disk>`, `sgdisk --print=/dev/<disk> > /root/<disk>-gpt-print-<timestamp>.txt`.
   - Depois `sgdisk -e /dev/<disk>` para mover o backup GPT ao final do disco, e `partprobe /dev/<disk>` ou `partx -u /dev/<disk>`.
   - Regla: faça isso antes do growpart, porque um backup GPT antigo pode fazer o kernel perceber menos espaço do que existe.
   - Regra: se o hipervisor permitir, crie um snapshot antes; os backups locais reduzem o risco, não o substituem.
3. Faça a partição crescer.
   - Use `growpart /dev/<disk> <numero-partizione>` para a última partição adjacente ao espaço livre; verifique com `lsblk` que o espaço esteja realmente depois dessa partição.
   - Regla: use a ferramenta de crescimento em vez de um editor interativo, porque é mais seguro e evita escritas múltiplas na tabela.
   - Regla: se a partição não for a última ou o espaço livre não for contíguo, pare: não é possível estendê-la simplesmente.
4. Atualize o volume físico.
   - Execute `pvresize /dev/<disk><partizione>`.
   - Regra: use a partição existente como PV, não o disco inteiro, salvo configuração correta; verifique com `pvs`.
5. Faça o volume lógico e o filesystem crescerem.
   - Identifique o LV com `lvs` ou `lvdisplay` e use o caminho completo, por exemplo `/dev/mapper/<vg>-<lv>` ou `/dev/<vg>/<lv>`.
   - Execute `lvextend -l +100%FREE -r /dev/mapper/<vg>-<lv>`.
   - Regra: `-r` inicia o crescimento do filesystem; use-o só se o filesystem suportar resize online. Se não suportar, estenda o LV e depois use o comando de resize adequado ao filesystem, verificando-o antes.
   - Regra: se depois do `pvresize` o VG tiver espaço livre zero, não force: é preciso um disco novo como PV ou um disco virtual maior.
6. Verifique o resultado.
   - Execute `df -hT <montatura>`, `lsblk`, `pvs`, `vgs`, `lvs`, `findmnt <montatura>`.
   - Confira se o filesystem e o LV estão maiores, se o VG tem o espaço esperado e se a montagem permanece ativa sem reinicialização ou restart de serviços/containers.
   - Regra: não considere o trabalho feito só se `df` mudar: verifique também `lvs` e `vgs`.
   - Execute `sgdisk -v /dev/<disk>` para controlar a tabela; um aviso sobre partição não alinhada a 2048 setores não bloqueia se não houver LUKS, mas para cifragem futura convém realinhar.

## Resultado requerido
Partição, PV, LV e filesystem estendidos online, montagem funcionando, nenhuma reinicialização. Forneça valores antes/depois, comandos usados, backups criados e avisos sobre espaço VG residual, alinhamento e número de segmentos LV.
