// The Lampshade Oscillator's own engine, playing a tune of ours. From this folder's parent: cl /O2 /EHsc /std:c++17 /I "..\Lampshade Oscillator\dsp" clips\shade.cpp /Fo:build\ /Fe:build\shade.exe, then build\shade.exe
#include "Engine.h"
#include <cstdio>
using namespace lamp;
int main()
{
    Engine e; e.prepare (48000); Settings s; s.plate = 0.4; s.plateTime = 5; s.strike.hard = 0.65; FILE* f = std::fopen ("build/shade.f32", "wb");
    struct Note { double at, key, hard; }; const Note tune[] { { 4.6, 64, .6 }, { 6.4, 69, .7 }, { 8.0, 67, .6 }, { 9.8, 59, .7 } };       // after the strike, the same shade without its strikes
    const int n = 48000 * 21; for (int i = 0; i < n; ++i)
    {
        if (i == 4800) e.on (own, 0.8, s);
        for (auto& k : tune) if (i == (int) (k.at * 48000)) { s.strike.cut = 0.06; s.strike.rise = 0.18; e.on (k.key, k.hard, s); }
        if (i == (int) (10.6 * 48000)) { s.struck = 1; s.rebuilt = 0.9; s.drift = 1; s.driftSpeed = 1.6; s.bank.rise = 2.5; s.bank.fall = 3.5; s.strike.cut = 0.06; s.strike.rise = 1.5; e.on (57, 0.45, s, 5.5); }      // and the twelve oscillators
        const auto p = e.next (s); const float v[2] { (float) p.left, (float) p.right }; std::fwrite (v, 4, 2, f);
    }
    std::fclose (f);
}
