# 🛡️ Simulação Educacional de Ransomware e Keylogger em Python

> ⚠️ **AVISO LEGAL**
> Este projeto tem **finalidade exclusivamente educacional**. Todas as simulações foram
> realizadas em **ambiente Linux isolado e controlado**, sem qualquer intuito malicioso.
> **Nunca execute** estes scripts em sistemas reais ou de terceiros. O uso indevido
> é de inteira responsabilidade do usuário e pode configurar crime (Lei 12.737/2012).

---

## 📚 Sobre o Projeto

Desafio prático do bootcamp **Santander Cibersegurança do Zero** promovido pela **DIO**,
com o objetivo de compreender, na prática, como funcionam ameaças como **ransomware**
e **keylogger**, e como um **Analista de Segurança** pode atuar na **prevenção e detecção**.

As simulações foram desenvolvidas em **Linux**, embora esse tipo de ataque seja mais
comum em ambientes **Windows**.

---

## 🎯 Objetivos de Aprendizagem

- Compreender o funcionamento prático de ransomware e keylogger;
- Identificar como esses malwares exploram vulnerabilidades técnicas e humanas;
- Programar scripts simples em Python simulando ataques reais em ambiente controlado;
- Refletir sobre estratégias de defesa e prevenção;
- Documentar experimentos e utilizar o GitHub como portfólio técnico.

---

## 🔒 Ransomware Simulado

### O que é?
Ransomware é um tipo de malware que **criptografa arquivos** da vítima e exige um
"resgate" (ransom) para liberar a chave de descriptografia.

### Criptografia de arquivos
```bash
python3 ransomware.py
```
![Execução do ransomware](images/01-ransomware-criptografia.png)

### Mensagem de resgate
![Mensagem de resgate](images/02-ransomware-mensagem-resgate.png)

### Descriptografia de arquivos
```bash
python3 descriptografar.py
```
![Descriptografia](images/03-ransomware-descriptografia.png)

---

## ⌨️ Keylogger Simulado

### O que é?
Keylogger é um software que **captura as teclas digitadas** pelo usuário, podendo
armazená-las em arquivo ou enviá-las para um atacante.

### Instalação da biblioteca `pynput`
```bash
pip install pynput
```

### Execução do script de captura
```bash
python keylogger.py
```
![Captura de teclas](images/04-keylogger-captura.png)

### Envio automático por e-mail
```bash
python3 keylogger_email.py
```
![Envio por e-mail](images/05-keylogger-email.png)

### Tornando o script mais furtivo
Alterando a extensão para que fique oculto:
```bash
mv keylogger.py keylogger.pyw
```
Executando em segundo plano sem alertar o usuário:
```bash
sudo ./venv/bin/python keylogger.pyw
```
![Script oculto](images/06-keylogger-oculto.png)

---

## 🛡️ Prevenção e Detecção

| Medida | Descrição |
|--------|-----------|
| **Antivírus e Firewall atualizados** | Primeira linha de defesa contra ameaças conhecidas. |
| **Monitoramento de comportamento** | Detectar ações anômalas de aplicativos em tempo real. |
| **Consciência do usuário** | Não clicar em links suspeitos, anexos desconhecidos ou executar scripts não confiáveis. |
| **Ambientes isolados (sandbox)** | Testar códigos suspeitos em VMs ou containers, nunca em máquina pessoal. |

> 💡 **"A melhor defesa contra um malware não é o antivírus nem o firewall,
> mas sim o nosso conhecimento."**

---

## 🧠 Reflexão Final

O intuito das simulações foi **compreender como os códigos funcionam** para reconhecer
uma ameaça cibernética e **pensar como um Analista de Segurança**, antecipando riscos
e evitando que esse tipo de ataque chegue a um sistema real.

---

## 📂 Comandos Utilizados (Linux vs. Windows)

### Ransomware
| Ação | Linux | Windows |
| :--- | :--- | :--- |
| **Criptografar arquivos** | `python3 ransomware.py` | `python ransomware.py` |
| **Descriptografar arquivos** | `python3 descriptografar.py` | `python descriptografar.py` |

### Keylogger
| Ação | Linux | Windows |
| :--- | :--- | :--- |
| **Instalar dependência** | `pip install pynput` | `pip install pynput` |
| **Executar script** | `python keylogger.py` | `python keylogger.py` |
| **Ocultar alterando extensão** | `mv keylogger.py keylogger.pyw` | `ren keylogger.py keylogger.pyw` |
| **Executar em segundo plano** | `sudo ./venv/bin/python keylogger.pyw` | `pythonw keylogger.pyw` |
| **Enviar capturas por e-mail** | `python3 keylogger_email.py` | `python keylogger_email.py` |

> Para mais detalhes (incluindo ativação de `venv` e comandos de monitoramento/detecção), consulte [docs/comandos.md](docs/comandos.md).

---

## 📚 Referências

- [Python — Documentação Oficial](https://docs.python.org/3/)
- [Cryptography — Fernet](https://cryptography.io/en/latest/fernet/)
- [pynput — Captura de teclado](https://pynput.readthedocs.io/)
- [smtplib — Envio de e-mails](https://docs.python.org/3/library/smtplib.html)
- [GitHub Quick Start](https://docs.github.com/pt/get-started/quickstart)

---

## 🙏 Créditos

- **Instrutora:** Isadora Ferrão
- **Bootcamp:** Santander Cibersegurança do Zero — [DIO](https://www.dio.me/)
- **Desafio:** Simulando um Malware de Captura de Dados Simples em Python e Aprendendo a se Proteger

---

## 📜 Licença

Este projeto está sob a licença **MIT**. Consulte o arquivo [LICENSE](LICENSE) para mais detalhes.
