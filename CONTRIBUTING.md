# 🤝 Manual de Contribuição

<a href="https://github.com/Frank1br/FatecConnect/blob/main/README.md">Não leu o README do projeto ainda? Clique aqui!</a>

## Pull Requests (PR)

### Criando um PR para bugs ou ajustes no código (🎁 release/* ou 🔥 hotfix/*)
- Use um título **claro e descritivo** que torne possível saber o que será tratado na PR somente de olhar.
- Descreva o bug ou ajuste no código com o **máximo de detalhes possível** e também explique o porquê do bug ou ajuste ser relevante *(exemplo: o bug impede usuários de realizar login no sistema, o sistema responde melhor com esse ajuste)*
- Se aplicável, mostre como o bug pode ser replicado, **passo a passo**. *(prints e vídeos são bem-vindos)*
- Se aplicável, explique qual o **funcionamento esperado** e qual o **funcionamento atual** (que supostamente está com problema)?
- Pode ser solicitado que você explique ou corrija certas partes do código.

**Para hotfixes**: caso seja julgado que o bug é **urgente**, a branch do PR **(🔥 hotfix/um-bug-urgente)** será mesclada na branch de produção **main** e **develop**.

**Para releases**: caso seja aprovada, a branch do PR **(🎁 release/um-pequeno-ajuste)** será mesclada na branch de produção **main** e **develop**.

**Não é necessário** abrir PR para bugs ou ajustes pequenos na **develop**. Nesse caso específico, você pode corrigir e mesclar diretamente **DESDE QUE** não impacte outras funcionalidades.

### Criando um PR para features (🚀 feature/*)
- Use um título **claro e descritivo** da sua feature.
- Descreva sua feature sugerida com o **máximo de detalhes possível**.
- Explique como essa feature agrega no projeto *ou* descreva o comportamento atual e explique qual comportamento você esperava e por quê.
- Pode ser solicitado que você explique ou corrija certas partes do código.

Caso sua feature seja aprovada, a branch do PR **(🚀 feature/uma-boa-feature)** será mesclado na branch **develop**.

### Ordem de prioridade (quanto maior a posição, maior a prioridade)
- 🔥 **hotfix** - bugs/problemas **críticos** que não podem esperar
- 🎁 **release** - testes finais, correções de bugs/problemas pequenos, ajustes de última hora
- 🚀 **feature** - funcionalidades novas

❗ **Pull Requests que não seguirem as diretrizes acima NÃO serão aprovados.**

**Última atualização:** 23 de outubro de 2025

**Responsável pela aprovação dos Pull Requests:** Thiago Monteiro <a href="https://github.com/thiimont">(thiimont)</a>
