# Comandos Úteis de Laboratório (Linux)

> Utilize estes comandos apenas em **ambiente virtualizado e isolado**.

## 1. Preparação do Ambiente Python

```bash
# Criar e ativar ambiente virtual
python3 -m venv .venv
source .venv/bin/activate
```

## 2. Verificação de Arquivos de Teste

```bash
# Listar arquivos na pasta de testes do ransomware
ls -la ransomware/arquivos_teste/

# Verificar conteúdo antes e depois da simulação
cat ransomware/arquivos_teste/exemplo.txt
```

## 3. Monitoramento e Detecção (Blue Team)

```bash
# Listar processos Python em execução
ps aux | grep python

# Verificar conexões de rede ativas
ss -tulnp
```
