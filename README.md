# Galeria — VIVVA+ Paranaguá (ACL Construtora)

Galeria de imagens do empreendimento, injetada via script no 3DVista e hospedada no AWS S3.

## URLs de produção

| Arquivo | URL |
|---------|-----|
| Galeria | `https://skylineip.s3.sa-east-1.amazonaws.com/Tour+Virtual/ACL+Construtora/galeria-vivva/index.html` |
| Script  | `https://skylineip.s3.sa-east-1.amazonaws.com/Tour+Virtual/ACL+Construtora/galeria-vivva/inject.js` |

**S3:** `s3://skylineip/Tour Virtual/ACL Construtora/galeria-vivva/`
**GitHub:** https://github.com/LuizUltratour/galeria-acl-vivva.git

## Integração 3DVista

No JavaScript global do projeto:

```js
(function(){
  var s = document.createElement('script');
  s.src = 'https://skylineip.s3.sa-east-1.amazonaws.com/Tour+Virtual/ACL+Construtora/galeria-vivva/inject.js?v=' + Date.now();
  document.head.appendChild(s);
})();
```

Nos botões/hotspots (*Run JavaScript*):

```js
GaleriaImagens(1); // abre
GaleriaImagens(0); // fecha
```

O × da galeria envia `postMessage({action:'closeGallery'})`, tratado pelo `inject.js`.

## Arquivos

| Arquivo | Função |
|---------|--------|
| `index.src.html` | layout (editar aqui) |
| `index.html` | gerado por `build_index.py` |
| `build_index.py` | **catálogo**: categorias, nomes dos ambientes e quais renders pertencem a cada um |
| `generate_thumbs.py` | gera `assets/thumbs` (900 px) e `assets/large` (2560 px) |
| `inject.js` | loader para o 3DVista |
| `deploy.ps1` | deploy para o S3 |
| `assets/imagens/` | originais (fora do git e, por padrão, do S3) |

## Atualizar conteúdo

1. Coloque os renders em `assets/imagens/` (o número em `R05_N` identifica cada um).
2. Ajuste o `CATALOGO` em `build_index.py`.
3. `py generate_thumbs.py --force`, `py build_index.py`, `./deploy.ps1` e `git push`.

## Identidade

Fundo `assets/bg.png` (marinho `#050C2D`), destaque laranja `#F96500`, fonte Outfit.
