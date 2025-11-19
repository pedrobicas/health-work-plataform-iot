# ESP32 → ThingsBoard (Wokwi + MicroPython)

Projeto de telemetria com ESP32 (MicroPython) enviando dados para o ThingsBoard via MQTT. Usa sensores DHT22 (temperatura/umidade), LDR (luminosidade) e MPU6050 (aceleração/postura). Inclui diagrama Wokwi para simulação.

![Montagem dos sensores](./esp32.png)

## Arquivos
- `main.py`: código principal (WiFi, MQTT e leitura dos sensores)
- `mpu6050.py`: biblioteca MicroPython para o MPU6050
- `diagram.json`: diagrama de conexão no Wokwi (ESP32 + DHT22 + LDR + MPU6050)
- `libraries.txt`: dependências Wokwi (MPU6050)
- `wokwi-project.txt`: link do projeto Wokwi

## Telemetria enviada
Topic MQTT: `v1/devices/me/telemetry`

Payload JSON (exemplo):
```json
{
  "temperatura": 24.7,
  "umidade": 52.1,
  "luminosidade": 73.42,
  "postura": "neutra"
}
```

### Regras de leitura
- DHT22: temperatura/umidade (pino `15`)
- LDR: ADC em `Pin(34)` com `ADC.ATTN_11DB` → mapeado para 0–100%
- MPU6050: I2C `SCL=22`, `SDA=21`; postura baseada em `AcY`:
  - `abs(AcY) > 9000` → `inclinada`
  - `abs(AcY) > 4000` → `neutra`
  - caso contrário → `boa`

## Configuração do ThingsBoard
1. Crie um Device no ThingsBoard (tenant) e copie o `Access Token`.
2. Ajuste em `main.py`:
   - `MQTT_BROKER`: domínio do ThingsBoard (ex.: `demo.thingsboard.io` ou seu host)
   - `MQTT_USER`: `Access Token` do Device
   - `MQTT_PASSWORD`: deixe vazio
3. Em dashboards do ThingsBoard, mapeie os atributos de telemetria para gráficos/indicadores.

## WiFi / Rede
- Wokwi simula WiFi com SSID `Wokwi-GUEST` (já configurado em `main.py`).
- Em hardware real, troque para seu SSID/senha e garanta acesso ao broker MQTT do ThingsBoard.

## Simulação no Wokwi
1. Abra o link do `wokwi-project.txt` ou importe os arquivos no Wokwi.
2. Certifique-se de que o `diagram.json` está presente.
3. Rode a simulação; veja logs no Serial Monitor.
4. Verifique no ThingsBoard se a telemetria está chegando.

## Execução (MicroPython)
1. Grave `main.py` e `mpu6050.py` no ESP32 (Thonny/rshell/ampy).
2. Ajuste o token/host MQTT em `main.py`.
3. Reinicie o ESP32; acompanhe pelo Serial.

## Boas práticas
- Não versionar tokens reais; use variáveis de ambiente/segredos.
- Para evitar spam de telemetria, o código só publica quando detecta mudança no payload.
- Se o broker for interno, abra a porta MQTT/TCP e DNS adequados.

## Troubleshooting
- `Falha ao conectar ao MQTT`: cheque host/porta, token do device e rede.
- `Sem dados no TB`: confirme o topic, device ativo e payload JSON.
- `MPU6050 sem leitura`: verifique conexões I2C (`SCL=22`, `SDA=21`) e alimentação `3V3/GND`.
- `Luminosidade zerada`: confirme `ADC(34)` e atenuação `ADC.ATTN_11DB`.

## Mapeamento de pinos (diagram.json)
- DHT22 → `VCC=3V3`, `GND`, `DATA=15`
- LDR → `VCC=3V3`, `GND`, `OUT=34`
- MPU6050 → `VCC=3V3`, `GND`, `SCL=22`, `SDA=21`

## Integrantes

- Pedro Bicas – RM 99534
- Gabriel Doms – RM 98630
- Lucas Vassão – RM 98607