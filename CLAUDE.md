# codestyle-memory

Bir geliştiricinin kodlama alışkanlıklarını (isimlendirme, mimari, hata yönetimi, yorum, test,
bağımlılıklar, format, kalıplar) öğrenip AI'ın yazdığı kodun bu stile uymasını sağlayan sistem.
Lokal LLM yok: analizi Claude Code skill'i yapar, objektif metrikleri Python `ast` toplar,
alışkanlıklar markdown "habit kartları" olarak yazılıp Qdrant'ta saklanır, MCP sunucusu üzerinden
kod yazmadan önce sorgulanır. Üniversite projesi; hocaya sunulacak, kod temiz ve belgeli olmalı.

## Akış

```
analyze_metrics (ast) -> extract-coding-habits skill -> habits/*.md (habit kartları)
  -> ingest_habits (parse + fastembed) -> Qdrant -> MCP sunucusu
  -> write-in-my-style skill (search_habits + get_style_profile) -> kullanıcının stilinde kod
```

## Oturum başında

Önce `docs/PROGRESS.md`'yi oku; gerekirse `docs/DECISIONS.md` ve `docs/ARCHITECTURE.md`'ye bak.
Tüm kodu baştan okuma, sadece o aşamada ilgili dosyaları oku.

## Teknoloji yığını

- Python 3.12 (`.python-version`), `requires-python >=3.11`, paket yönetimi `uv`
- Qdrant via `qdrant-client`: gömülü mod varsayılan (`.qdrant_data/`), Docker ile sunucu modu
  (`CODESTYLE_QDRANT_URL`). Testlerde `:memory:`.
- `fastembed`, model `BAAI/bge-small-en-v1.5` (config'den değişir)
- `mcp>=2.0,<3` (FastMCP'nin yeni adı: `from mcp.server.mcpserver import MCPServer`), stdio
- Pydantic + pydantic-settings (env öneki `CODESTYLE_`), PyYAML, pytest, ruff

## Komutlar

```bash
uv sync                      # bağımlılıkları kur
uv run pytest                # tüm testler
uv run pytest -m "not slow"  # gerçek embedding modelini indirmeyen hızlı testler
uv run ruff check .          # lint (ANN ve D kuralları dahil)
uv run ruff format .         # format (kontrol: --check)
docker compose up -d         # opsiyonel Qdrant sunucusu
```

## Çalışma kuralları

- Aşama aşama ilerle (0-6, bkz. `docs/ARCHITECTURE.md`). Her aşama sonunda DUR: ne yapıldı,
  nasıl test edilir, commit mesajı önerisi; onay bekle.
- **Asla commit atma.** Aşama sonunda tek satırlık İngilizce commit mesajı öner ve Türkçesini de
  yaz; commit'i kullanıcı atar.
- Durmadan önce `docs/PROGRESS.md`'yi güncelle; yeni karar varsa `docs/DECISIONS.md`'ye
  "Karar / Neden / Alternatifler" formatında ekle; plan değiştiyse `docs/ARCHITECTURE.md`'yi güncelle.
- Kullanıcıyla Türkçe yaz. Kod, tanımlayıcılar, docstring'ler ve habit kartları İngilizce.
- Fonksiyonlarda type hint ve kısa docstring (ruff zorunlu kılar; testler muaf).
- Sır/API anahtarı koda gömülmez; gerekirse `.env`.
- Gereksiz bağımlılık ekleme; eklersen nedenini açıkla ve DECISIONS.md'ye yaz.
