# TV Box (RK3528) y editores en móvil

**Estado: experimental, sin compilar ni probar en un dispositivo.**

## Compilar para TV Box

Después de seguir `COMPILING.md`:

```bash
./scripts/apply-tvbox-patch.sh
haxelib run lime rebuild android
haxelib run lime build android -release -DTV_BOX
```

`-DTV_BOX` usa texturas PNG en vez de ASTC y muestra el juego en el launcher de Android TV.

## Límite conocido: texturas de más de 4096 px

La Mali-450 no suele admitir texturas mayores de 4096 px. Estas probablemente no se vean:

- `shared/images/characters/`: `BOYFRIEND`, `gfTankmen`, `bfHoldingGF-DEAD`, `pico/explosion-death/spritemap1`
- `week7/images/erect/masks/`: `tankmanCaptainBloody_mask`, `gfTankmen_mask`
- `weekend1/images/`: `bgConcept`, `picoBlazinDeathConfirm`
- `sserafim/images/`: `floor`, `bg`, `back-tables`, `cutscene/floor-cutscene`
- `preload/images/`: `freeplay/backingCards/pico/topLoop`, `freeplay/backingCards/pico/pico-confirm/spritemap1`, `storymenu/props/spaghetti`, `charSelect/lockedChill/spritemap1`

## Editores en móvil

Entra a `OPTIONS` y elige `OPEN DEBUG MENU`. Necesitan pantalla táctil o mouse; los atajos requieren teclado.
