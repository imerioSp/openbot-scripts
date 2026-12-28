---
name: repository-threat-model
description: Produz um modelo de ameaça de segurança de aplicações baseado no repositório, com ativos, fronteiras, caminhos de abuso, prioridades e mitigações. Usa apenas quando a modelagem de ameaças for explicitamente pedida.
---

<!-- Modified by OpenBot from OpenAI's security-threat-model skill. See NOTICE.txt. -->

# Modelo de ameaça do repositório

Constrói o modelo a partir de evidência do repositório em vez de uma checklist genérica. Estabelece os componentes no âmbito, as hipóteses de deploy, os pontos de entrada, os data stores, as integrações externas e as fronteiras de confiança. Separa o comportamento em runtime do desenvolvimento e do tooling de CI.

Identifica os ativos que carregam o risco e as capacidades do atacante plausíveis para o ambiente indicado. Regista também as não-capacidades significativas do atacante para não exagerar a gravidade.

Descreve um conjunto pequeno de caminhos de abuso concretos. Para cada um, liga um objetivo do atacante a um ponto de entrada, uma fronteira cruzada, um ativo afetado, controles existentes e o impacto resultante. Classifica-o usando verosimilhança e impacto qualitativos com uma breve justificação.

Pede apenas o contexto em falta que mudaria materialmente o âmbito ou a ordenação. Marca explicitamente as hipóteses não resolvidas. Recomenda mitigações no componente ou na fronteira onde pertencem, distingue controles existentes do trabalho proposto e prefere mudanças específicas a conselhos genéricos.

Termina verificando que cada ponto de entrada importante e cada fronteira de confiança estejam representados e que cada afirmação arquitetónica possa ser rastreada até a evidência do repositório.
