// Crystal Palace's clip, from its own engine: sixteen plain tones round the pickup. Usage: palace file.f32 (48000, stereo)
#include "Engine.h"
#include <cmath>
#include <cstdio>
using namespace crystal;
int main (int, char** v)
{
    Engine e; const double sr = 48000; e.prepare (sr); Params p; p.patched.fill (true); p.pan.depth = 0.7f; p.vaneWidth = 1; p.gap = 0.1f; p.motor.inertia = 1.2f; p.motor.speed = 0.2f;
    const int notes[] = { 45, 57, 64, 69, 52, 60, 67, 76, 41, 57, 65, 72, 48, 55, 64, 71 };
    std::vector<std::vector<float>> tones; std::vector<const float*> in; const int total = (int) (19 * sr);
    for (int n : notes)
    {
        std::vector<float> x; const double hz = 440 * std::pow (2.0, (n - 69) / 12.0);
        for (int i = 0; i < total; ++i) { double s = 0; for (int h = 1; h <= 5; ++h) s += std::sin (2 * 3.14159265358979 * std::fmod (hz * h * i / sr, 1.0)) / (h * h); x.push_back ((float) (0.3 * s)); }
        tones.push_back (std::move (x));
    }
    std::vector<float> y; std::vector<float> l (480), r (480);
    for (int i = 0; i + 480 <= total; i += 480)
    {
        const double t = i / sr; p.motor.speed = t < 5 ? 0.2f : t < 9 ? 0.9f : t < 13.5 ? 7.0f : 0.15f;       // slow, stepping, a blur, and down again
        in.clear(); for (auto& x : tones) in.push_back (x.data() + i); e.process (in.data(), l.data(), r.data(), 480, p, {}, false);
        for (int k = 0; k < 480; ++k) { y.push_back (l[(size_t) k]); y.push_back (r[(size_t) k]); }
    }
    FILE* f = std::fopen (v[1], "wb"); std::fwrite (y.data(), 4, y.size(), f); std::fclose (f);
}
