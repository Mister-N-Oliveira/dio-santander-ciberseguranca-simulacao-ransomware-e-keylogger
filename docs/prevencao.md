# Medidas de Prevenção, Detecção e Mitigação

Este documento reúne boas práticas para proteger sistemas Linux e ambientes corporativos contra **Ransomware** e **Keyloggers**.

---

## 1. Defesa contra Ransomware

| Camada | Medida Recomendada |
| :--- | :--- |
| **Prevenção** | Backups offline/imutáveis (regra 3-2-1), princípio do menor privilégio, atualização contínua de pacotes |
| **Detecção** | Monitoramento de integridade de arquivos (`auditd`, `AIDE`, `Wazuh`) e alertas de alteração em massa |
| **Resposta** | Isolamento imediato do host da rede, análise forense e restauração a partir de backups validados |

---

## 2. Defesa contra Keyloggers

| Camada | Medida Recomendada |
| :--- | :--- |
| **Prevenção** | Autenticação multifator (MFA), uso de gerenciadores de senhas, restrição de acesso a `/dev/input/event*` |
| **Detecção** | Auditoria de processos em segundo plano (`ps aux`), inspeção de conexões (`ss -tulnp`) e verificação de persistência (`cron`, `systemd`) |
| **Resposta** | Encerramento do processo suspeito, remoção de persistência, troca imediata de credenciais em dispositivo limpo |
