#  ITU-R BT.656 to RGB

ITU-R BT.656 - UYVY

BT.601, limitet range: Y[16..235], Cb,Cr[16..240]

YCbCr 4:2:2
SAV (Start of Active Video) - FF 00 00 XY
EAV (End of Active Video) 

BT.656 - Cb0, Y0, Cr0, Y1, Cb1, Y2, Cr1, Y3, ...

YCbCr 4:2:2 - Y0, Cb0, Y1, Cr0, Y2, Cb1, Y3, Cr1, ...

YCbCr 4:1:1 - Cb0, Y0, Y1, Cr0, Y2, Y3, Cb1, Y4, Y5, Cr1, Y6, Y7, ...

YCbCr 4:4:4 - Y0, Cb0, Cr0, Y1, Cb1, Cr1, ...

YCbCr 4:2:2 to RGB
```
    Y' = Y - 16
    Cb' = Cb - 128
    Cr' = Cr - 128
    R = 1.164 * Y' + 1.596 * Cr'
    G = 1.164 * Y' - 0.392 * Cb' - 0.813 * Cr'
    B = 1.164 * Y' + 2.017 * Cb'
```

RGB to YCbCr
```
    Y =  0.299 * R + 0.587 * G + 0.114 * B
    Pb = 0.564 * (B - Y)
    Pr = 0.713 * (R - Y)
    Cb = Pb + 128
    Cr = Pr + 128
```
or
```
    Y =  0.299 * R + 0.587 * G + 0.114 * B
    Cb = 0.564 * (B - Y) + 128
    Cr = 0.713 * (R - Y) + 128
```
or
```
    Y =    0.299 * R +  0.587 * G +  0.114 * B
    Cb = -0.1686 * R - 0.3311 * G +    0.5 * B + 128
    Cr =     0.5 * R - 0.4185 * G - 0.0813 * B + 128
```

# available data order

YUYV - Y0, Cb0, Y1, Cr0, ...

UYVY - Cb0, Y0, Cr0, Y1, ...

YVYU - Y0, Cr0, Y1, Cb0, ...

VYUY - Cr0, Y0, Cb0, Y1, ...

YUYV = YUY2 = V422 = YUNV

U = Cb, V = Cr

# plane formats

YV16 = [Y0, Y1, ...][Cr0, Cr1, ...][Cb0, Cb1, ...]

NV16 = [Y0, Y1, ...][Cb0, Cr0, Cb1, Cr1, ...]

YUV422P = [Y0, Y1, ...][Cb0, Cb1, ...][Cr0, Cr1, ...]

YUV422P = I422

YUV = YCbCr

# YUV dencity

YUV 4:2:0

YUV 4:1:1

YUV 4:2:2

YUV 4:4:4

