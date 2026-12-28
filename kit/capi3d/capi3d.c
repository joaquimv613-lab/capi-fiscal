/* Capi 3D: raymarching de SDF (formas suaves) com acabamento de brinquedo de vinil.
   Renderiza uma "parte" da Capi (corpo, cabeça, gravata, orelha) vista de frente com giro (yaw).
   Coordenadas "locais" iguais às do kit (x para a direita, y para baixo; pés em y=212).
   uso: capi3d PARTE YAW_GRAUS ESCALA X0 Y0 X1 Y1 > saida.raw   (RGBA float premultiplicado, linha a linha)
   PARTE: 0 corpo, 1 cabeça, 2 gravata, 3 orelha */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

typedef struct { float x, y, z; } v3;
static inline v3 V(float x, float y, float z) { v3 r = {x, y, z}; return r; }
static inline v3 add(v3 a, v3 b) { return V(a.x + b.x, a.y + b.y, a.z + b.z); }
static inline v3 sub(v3 a, v3 b) { return V(a.x - b.x, a.y - b.y, a.z - b.z); }
static inline v3 mul(v3 a, float s) { return V(a.x * s, a.y * s, a.z * s); }
static inline v3 mulv(v3 a, v3 b) { return V(a.x * b.x, a.y * b.y, a.z * b.z); }
static inline float dot(v3 a, v3 b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
static inline float len(v3 a) { return sqrtf(dot(a, a)); }
static inline v3 nrm(v3 a) { return mul(a, 1.0f / len(a)); }
static inline float clampf(float x, float a, float b) { return x < a ? a : (x > b ? b : x); }
static inline float mixf(float a, float b, float t) { return a + (b - a) * t; }
static inline v3 mix3(v3 a, v3 b, float t) { return add(a, mul(sub(b, a), t)); }

static float sdEll(v3 p, v3 r) {
    float k0 = len(V(p.x / r.x, p.y / r.y, p.z / r.z));
    float k1 = len(V(p.x / (r.x * r.x), p.y / (r.y * r.y), p.z / (r.z * r.z)));
    return k0 * (k0 - 1.0f) / (k1 + 1e-6f);
}
static float sdRBox(v3 p, v3 b, float r) {
    v3 q = V(fabsf(p.x) - b.x + r, fabsf(p.y) - b.y + r, fabsf(p.z) - b.z + r);
    v3 m = V(fmaxf(q.x, 0), fmaxf(q.y, 0), fmaxf(q.z, 0));
    return len(m) + fminf(fmaxf(q.x, fmaxf(q.y, q.z)), 0.0f) - r;
}
static float smin(float a, float b, float k) {
    float h = clampf(0.5f + 0.5f * (b - a) / k, 0, 1);
    return mixf(b, a, h) - k * h * (1 - h);
}

static int PART; static float CY, SY;  /* cos/sen do giro */
static float WMZ;                        /* quanto do ponto é focinho (0..1), para misturar a cor */
#pragma omp threadprivate(WMZ)

/* SDF em coordenadas do modelo (y para cima). mat: 1 pelo, 2 focinho, 3 gravata, 4 orelha (dentro), 5 pé */
static float map(v3 w, int *mat) {
    /* gira o modelo (yaw) */
    v3 p = V(CY * w.x - SY * w.z, w.y, SY * w.x + CY * w.z);
    float d; int m = 1;
    if (PART == 0) {
        float b = sdEll(sub(p, V(0, -126, 0)), V(118, 88, 96));
        b = smin(b, sdEll(sub(p, V(0, -160, 4)), V(110, 58, 90)), 30);
        float fl = sdEll(sub(p, V(-58, -198, 26)), V(36, 18, 40));
        float fr = sdEll(sub(p, V(58, -198, 26)), V(36, 18, 40));
        float f = fminf(fl, fr);
        d = smin(b, f, 10); m = (f < b - 2) ? 5 : 1;
    } else if (PART == 1) {
        v3 hc = sub(p, V(0, 36, 0));
        float h = 0.5f * sdEll(hc, V(140, 122, 106)) + 0.5f * sdRBox(hc, V(134, 116, 100), 92);
        v3 mq = sub(p, V(0, -28, 70));
        float mz = 0.55f * sdEll(mq, V(96, 54, 48)) + 0.45f * sdRBox(mq, V(90, 50, 44), 40);
        float ck = fminf(sdEll(sub(p, V(-80, -8, 60)), V(34, 28, 30)), sdEll(sub(p, V(80, -8, 60)), V(34, 28, 30)));
        h = smin(h, ck, 26);
        d = smin(h, mz, 30); m = 1;
        WMZ = clampf((h - mz) / 14.0f + 0.5f, 0, 1);
    } else if (PART == 2) {
        /* gravata borboleta: dois laços achatados + nó */
        v3 q = sub(p, V(0, -98, 0));
        float ax = fabsf(q.x);
        v3 l = V(ax - 30, q.y + (ax - 30) * 0.08f, q.z);
        float lobe = sdEll(l, V(30, 21 - ax * 0.05f, 12));
        float knot = sdEll(q, V(13, 13, 13));
        d = smin(lobe, knot, 6); m = 3;
    } else {
        v3 q = sub(p, V(0, 0, 0));
        d = sdEll(q, V(22, 27, 13));
        float in = sdEll(sub(q, V(0, -2, 9)), V(12, 16, 8));
        m = (in < 0.5f && q.z > 2) ? 4 : 1;
    }
    *mat = m;
    return d;
}

static v3 normal(v3 p) {
    const float e = 0.35f; int mm;
    return nrm(V(map(add(p, V(e, 0, 0)), &mm) - map(sub(p, V(e, 0, 0)), &mm),
                 map(add(p, V(0, e, 0)), &mm) - map(sub(p, V(0, e, 0)), &mm),
                 map(add(p, V(0, 0, e)), &mm) - map(sub(p, V(0, 0, e)), &mm)));
}
static float softshadow(v3 ro, v3 rd) {
    float res = 1, t = 2; int mm;
    for (int i = 0; i < 40 && t < 400; i++) {
        float h = map(add(ro, mul(rd, t)), &mm);
        res = fminf(res, 9.0f * h / t);
        if (res < 0.001f) break;
        t += clampf(h, 1.5f, 30);
    }
    return clampf(res, 0, 1);
}
static float ao(v3 p, v3 n) {
    float o = 0, s = 1; int mm;
    for (int i = 1; i <= 5; i++) {
        float h = 4.0f * i;
        o += (h - map(add(p, mul(n, h)), &mm)) * s; s *= 0.7f;
    }
    return clampf(1 - o * 0.018f, 0, 1);
}
static v3 lin(float r, float g, float b) { return V(powf(r, 2.2f), powf(g, 2.2f), powf(b, 2.2f)); }

int main(int argc, char **argv) {
    if (argc < 8) { fprintf(stderr, "uso: capi3d PARTE YAW ESCALA X0 Y0 X1 Y1\n"); return 1; }
    PART = atoi(argv[1]); float yaw = atof(argv[2]) * 3.14159265f / 180; float S = atof(argv[3]);
    float X0 = atof(argv[4]), Y0 = atof(argv[5]), X1 = atof(argv[6]), Y1 = atof(argv[7]);
    CY = cosf(yaw); SY = sinf(yaw);
    int Wp = (int)((X1 - X0) * S + 0.5f), Hp = (int)((Y1 - Y0) * S + 0.5f);
    float *out = calloc((size_t)Wp * Hp * 4, sizeof(float));
    v3 key = nrm(V(-0.55f, 0.7f, 0.6f)), fill = nrm(V(0.8f, 0.05f, 0.55f)), rim = nrm(V(0.6f, 0.35f, -0.7f));
    v3 view = V(0, 0, 1);
    v3 keyC = lin(1.0f, 0.93f, 0.82f), fillC = lin(0.82f, 0.86f, 1.0f), ambC = lin(0.98f, 0.9f, 0.82f), rimC = lin(1.0f, 0.78f, 0.42f);
    v3 fur = lin(0.68f, 0.46f, 0.31f), furTop = lin(0.76f, 0.54f, 0.37f), muz = lin(0.60f, 0.41f, 0.28f);
    v3 belly = lin(0.93f, 0.78f, 0.60f), tie = lin(1.0f, 0.71f, 0.28f), earIn = lin(0.80f, 0.52f, 0.45f), foot = lin(0.62f, 0.40f, 0.25f);
    #pragma omp parallel for schedule(dynamic, 4)
    for (int j = 0; j < Hp; j++) {
        for (int i = 0; i < Wp; i++) {
            float lx = X0 + (i + 0.5f) / S, ly = Y0 + (j + 0.5f) / S;
            v3 ro = V(lx, -ly, 600), rd = V(0, 0, -1);
            float t = 0; int mat = 0, hit = 0;
            for (int k = 0; k < 160; k++) {
                float h = map(add(ro, mul(rd, t)), &mat);
                if (h < 0.05f) { hit = 1; break; }
                t += h; if (t > 1200) break;
            }
            if (!hit) continue;
            v3 p = add(ro, mul(rd, t)); v3 n = normal(p);
            v3 pm = V(CY * p.x - SY * p.z, p.y, SY * p.x + CY * p.z);   /* ponto no modelo (cores presas ao corpo) */
            v3 alb;
            if (mat == 3) alb = tie;
            else if (mat == 4) alb = earIn;
            else if (mat == 5) alb = foot;
            else {
                alb = mix3(fur, furTop, clampf((pm.y + 20) / 160, 0, 1));
                if (PART == 1) { int mm; map(p, &mm); alb = mix3(alb, muz, WMZ); }
                if (PART == 0) {   /* barriga clarinha */
                    float e = ((pm.x / 72) * (pm.x / 72) + ((pm.y + 150) / 52) * ((pm.y + 150) / 52));
                    float bt = clampf((1.15f - e) * 3.0f, 0, 1) * clampf(pm.z / 40, 0, 1);
                    alb = mix3(alb, belly, bt);
                }
            }
            float nk = dot(n, key);
            float dif = clampf((nk + 0.25f) / 1.25f, 0, 1);
            float sh = softshadow(add(p, mul(n, 1.0f)), key);
            float o = ao(p, n);
            float fl = clampf(dot(n, fill), 0, 1);
            float hemi = 0.55f + 0.45f * n.y;
            v3 col = mulv(alb, add(add(mul(keyC, 1.25f * dif * (0.35f + 0.65f * sh)), mul(fillC, 0.28f * fl)), mul(ambC, 0.42f * hemi * o)));
            /* luz rebatida do chão creme (clareia a parte de baixo) */
            float bounce = clampf(dot(n, nrm(V(0.0f, -1.0f, 0.45f))), 0, 1);
            col = add(col, mulv(alb, mul(lin(1.0f, 0.88f, 0.70f), 0.30f * bounce * o)));
            /* espalhamento sob a superfície (tom quente nas sombras) */
            col = add(col, mulv(alb, mul(V(0.9f, 0.35f, 0.18f), 0.10f * (1 - dif) * o)));
            /* brilho de vinil */
            v3 hv = nrm(add(key, view));
            float gloss = (mat == 3) ? 70.0f : 36.0f;
            float sp = powf(fmaxf(dot(n, hv), 0), gloss) * ((mat == 3) ? 0.55f : 0.32f) * sh;
            col = add(col, V(sp, sp * 0.96f, sp * 0.9f));
            /* luz de contorno âmbar */
            float fr = powf(1 - fmaxf(dot(n, view), 0), 3.0f);
            float rr = fr * clampf(dot(n, rim) + 0.45f, 0, 1.2f);
            col = add(col, mul(rimC, 0.75f * rr));
            /* tom: curva suave + gama */
            float *px = out + ((size_t)j * Wp + i) * 4;
            v3 c2 = V(col.x / (1 + col.x * 0.25f), col.y / (1 + col.y * 0.25f), col.z / (1 + col.z * 0.25f));
            px[0] = powf(clampf(c2.x * 1.12f, 0, 1), 1 / 2.2f); px[1] = powf(clampf(c2.y * 1.12f, 0, 1), 1 / 2.2f);
            px[2] = powf(clampf(c2.z * 1.12f, 0, 1), 1 / 2.2f); px[3] = 1;
        }
    }
    int hdr[2] = {Wp, Hp}; fwrite(hdr, sizeof(int), 2, stdout);
    fwrite(out, sizeof(float), (size_t)Wp * Hp * 4, stdout);
    return 0;
}
