# Неделя 11 — тестовые токены и CLMM-пул Raydium

Задание основано на ветке [`students-vault-card`](https://github.com/0xnurda/vault-dev/tree/students-vault-card) и её скрипте `scripts/create-clmm-pool.ts`.

На этой неделе контракт не меняется. Скрипт `create-clmm-pool.ts`:

1. Создаёт два SPL-токена с 6 знаками после запятой и минтит по 1 000 000 каждого на кошелёк.
2. Получает конфигурацию комиссии Raydium CLMM для `tickSpacing = 60`.
3. Создаёт пул `TOKEN_A/TOKEN_B` на devnet со стартовой ценой 1:1.
4. Записывает адреса mint-ов, пула и транзакции в `devnet-pool.json`.

## Запуск

Нужны Rust, Solana CLI, Anchor 0.31.1, Node.js 18+, Yarn и примерно 1 SOL на кошельке devnet.

```bash
solana config set --url devnet
yarn install
yarn create-pool
```

По умолчанию используется `~/.config/solana/id.json` и `https://api.devnet.solana.com`. Можно указать кошелёк и RPC через `ANCHOR_WALLET` и `DEVNET_RPC`.

Результат появится в `devnet-pool.json` (он исключён из Git). Отправь ссылку на коммит со скриптом и адрес `poolId` со ссылкой на Solana Explorer в сети devnet.

Программа `simple_vault` и тесты недель 8–10 сохранены как база проекта. На 11-й неделе их менять не требуется.
