# Comandos Úteis de Laboratório (Linux vs. Windows)

> Utilize estes comandos apenas em **ambiente virtualizado e isolado**.

## 1. Preparação do Ambiente Python

### Linux
```bash
# Criar e ativar ambiente virtual
python3 -m venv .venv
source .venv/bin/activate
```

### Windows (PowerShell / CMD)
```powershell
# Criar ambiente virtual
python -m venv .venv

# Ativar no PowerShell
.\.venv\Scripts\Activate.ps1

# Ativar no CMD
.venv\Scripts\activate.bat
```

---

## 2. Execução do Ransomware Simulado

| Ação | Linux | Windows |
| :--- | :--- | :--- |
| **Criptografar** | `python3 ransomware.py` | `python ransomware.py` |
| **Descriptografar** | `python3 descriptografar.py` | `python descriptografar.py` |
| **Listar arquivos** | `ls -la ransomware/arquivos_teste/` | `dir ransomware\arquivos_teste\` |
| **Ler arquivo** | `cat ransomware/arquivos_teste/exemplo.txt` | `type ransomware\arquivos_teste\exemplo.txt` |

---

## 3. Execução do Keylogger Simulado

| Ação | Linux | Windows |
| :--- | :--- | :--- |
| **Instalar dependência** | `pip install pynput` | `pip install pynput` |
| **Executar script** | `python3 keylogger.py` | `python keylogger.py` |
| **Renomear para `.pyw`** | `mv keylogger.py keylogger.pyw` | `ren keylogger.py keylogger.pyw` |
| **Executar em segundo plano** | `sudo ./venv/bin/python keylogger.pyw` | `pythonw keylogger.pyw` |
| **Enviar por e-mail** | `python3 keylogger_email.py` | `python keylogger_email.py` |

> **Nota sobre `.pyw`:** No Windows, arquivos `.pyw` são executados nativamente pelo `pythonw.exe` sem abrir janela de terminal. No Linux, a extensão `.pyw` não oculta o terminal automaticamente, sendo necessário rodar em segundo plano ou via ambiente virtual.

---

## 4. Monitoramento e Detecção (Blue Team)

### Linux
```bash
# Listar processos Python em execução
ps aux | grep python

# Verificar conexões de rede ativas
ss -tulnp
```

### Windows (PowerShell / CMD)
```powershell
# Listar processos Python em execução (PowerShell)
Get-Process python*

# Listar processos Python em execução (CMD)
tasklist | findstr python

# Verificar conexões de rede ativas
netstat -ano
```
