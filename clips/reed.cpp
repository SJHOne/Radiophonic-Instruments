// Blown Reed's own engine, playing a tune of ours. From this folder's parent: cl /O2 /EHsc /std:c++17 /I "..\Blown Reed\dsp" clips\reed.cpp /Fo:build\ /Fe:build\reed.exe, then build\reed.exe
#include "Engine.h"
#include <cstdio>
#include <cmath>
using namespace reed;
int main()
{
    Engine e; e.prepare (48000); Settings s; FILE* f = std::fopen ("build/reed.f32", "wb");
    struct Note { double at, key, length, breath; }; const Note tune[] {
        { 0.1, 69, .8, .6 }, { 1.0, 72, .4, .7 }, { 1.45, 71, .4, .6 }, { 1.9, 67, .8, .65 }, { 2.8, 64, 1.3, .8 },                                  // plain
        { 5.0, 81, 1.0, .6 }, { 6.1, 84, .6, .75 }, { 6.8, 83, .6, .6 }, { 7.5, 79, 1.0, .7 }, { 8.6, 76, 2.2, .85 },                                // the bass filtered away
        { 14.6, 81, 1.6, .7 }, { 16.4, 79, 1.0, .6 }, { 17.5, 84, 2.0, .8 }, { 19.7, 76, 2.6, .75 } };                                               // over a drone, with everything
    const int n = 48000 * 28; for (int i = 0; i < n; ++i)
    {
        const double t = i / 48000.0;
        if (i == (int) (4.6 * 48000)) { s.filter.on = { true, true, true, true }; s.filter.top = true; s.plate = 0.6; s.plateTime = 4.5; }
        if (i == (int) (12.0 * 48000)) { s.filter.low = 1900; s.drone.on = s.drone.hold = s.drone.fixed = true; s.drone.note = 45; s.drone.chord = 1; s.drone.breath = 0.7; s.drone.swell = 0.5; s.drone.level = 1.0; s.ring.on = true; s.ring.wander = 0.8; s.echo = 0.5; s.echoTime = 0.52; s.again = 0.55; e.drone (true, s); }
        if (i == (int) (22.8 * 48000)) { e.drone (false, s); s.drone.on = false; }
        s.breath = 0; for (auto& k : tune)
        {
            if (i == (int) (k.at * 48000)) e.on ((int) k.key, 0.8, s);
            if (i == (int) ((k.at + k.length) * 48000)) e.off ((int) k.key);
            const double u = (t - k.at) / k.length; if (u >= 0 && u < 1.08) s.breath = k.breath * (0.45 + 0.55 * std::sin (3.14159265 * std::min (1.0, 0.12 + 0.8 * u)));      // the wheel, up and a little down for each note
        }
        const auto p = e.next (s); const float v[2] { (float) p.left, (float) p.right }; std::fwrite (v, 4, 2, f);
    }
    std::fclose (f);
}
