#  ITU-R BT.656 to RGB

YCbCr 4:2:2
SAV - FF 00 00 XY
EAV

Cb0, Y0, Cr0, Y1, Cb1, Y2, Cr1, Y3...

```
    Y_tilda = Y - 16
    Cb_tilda = int(Cb) - 128
    Cr_tilda = int(Cr) - 128
    R = 1.164 * Y_tilda + 1.596 * Cr_tilda
    G = 1.164 * Y_tilda - 0.392 * Cb_tilda - 0.813 * Cr_tilda
    B = 1.164 * Y_tilda + 2.017 * Cb_tilda
```
