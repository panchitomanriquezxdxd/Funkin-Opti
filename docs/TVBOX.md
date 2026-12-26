# TV Box (RK3528) y editores en móvil

**Estado: experimental, sin probar en un dispositivo.**

## APK para TV

El workflow `Build` genera `Funkin-0.8.7-tv.apk`: usa texturas PNG, aparece en el inicio de Android TV con su banner,
admite OpenGL ES 2.0, trae anti-aliasing y shaders desactivados (se pueden activar en Options) y el control remoto
funciona como teclado: flechas, OK para aceptar y Atrás para volver.

Para compilarlo a mano, después de seguir `COMPILING.md`:

```bash
./scripts/apply-tvbox-patch.sh
haxelib run lime rebuild android
haxelib run lime build android -release -DTV_BOX
```

## Límite conocido: texturas de más de 4096 px

La Mali-450 no suele admitir texturas mayores de 4096 px. Estas probablemente no se vean:

- `shared/images/characters/`: `BOYFRIEND`, `gfTankmen`, `bfHoldingGF-DEAD`, `pico/explosion-death/spritemap1`
- `week7/images/erect/masks/`: `tankmanCaptainBloody_mask`, `gfTankmen_mask`
- `weekend1/images/`: `bgConcept`, `picoBlazinDeathConfirm`
- `sserafim/images/`: `floor`, `bg`, `back-tables`, `cutscene/floor-cutscene`
- `preload/images/`: `freeplay/backingCards/pico/topLoop`, `freeplay/backingCards/pico/pico-confirm/spritemap1`, `storymenu/props/spaghetti`, `charSelect/lockedChill/spritemap1`

## Editores en móvil

Entra a `OPTIONS` y elige `OPEN DEBUG MENU`. Necesitan pantalla táctil o mouse; los atajos requieren teclado.
