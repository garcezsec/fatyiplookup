# FATY Lookup

Ferramenta de terminal para consultar informações de um IP ou domínio. Usa somente a biblioteca padrão do Python e os dados da API [ip-api.com](https://ip-api.com).

## Funcionalidades

- Consulta por IP ou domínio
- Consulta do seu próprio IP público
- Localização aproximada, com link para o Google Maps
- Informações de rede: provedor, organização, ASN e DNS reverso
- Indicação de rede móvel, proxy/VPN/Tor e hospedagem/data center

## Requisitos

- Python 3.6 ou superior
- Conexão com a internet

Não é necessário instalar dependências.

## Como usar

Execute o script (ajuste o nome se o seu arquivo for diferente):

```bash
python faty_lookup.py
```

No Linux ou macOS, use `python3`.

Depois, digite um IP ou domínio no prompt:

```
$-> 8.8.8.8
$-> github.com
```

## Comandos

| Entrada | Ação |
|---|---|
| Enter (vazio) | Consulta o seu próprio IP |
| `clear`, `cls` ou `limpar` | Limpa a tela |
| `exit`, `sair`, `q` ou Ctrl+C | Encerra o programa |

## Limitações

- A localização por IP é aproximada e não indica o endereço exato de uma pessoa.
- O plano gratuito da ip-api.com permite até 45 requisições por minuto e é destinado a uso não comercial.
- No plano gratuito, a consulta é feita por HTTP, sem criptografia.
