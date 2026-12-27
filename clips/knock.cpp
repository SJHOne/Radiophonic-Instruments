// The Knock Machine's own engine and barrel, playing a pattern of ours. From this folder's parent: cl /O2 /EHsc /std:c++17 /I "..\The Knock Machine\dsp" clips\knock.cpp /Fo:build\ /Fe:build\knock.exe, then build\knock.exe
#include "Engine.h"
#include <cstdio>
using namespace knock;
int main()
{
    Engine e; e.prepare (48000); Settings s; s.vary = .2; s.plate = .22; s.plateTime = 2.2; s.output = .7; FILE* f = std::fopen ("build/knock.f32", "wb");
    // Each row has its pegs, and the turn of the barrel in which they are put in.
    struct Row { int kind, turn; const char* pegs; }; const Row rows[] {
        { greatDrum, 0, "X.....o.X......." }, { claves, 0, "X..X..X...X.X..." }, { handBass, 1, "...X......X....." }, { handTone, 1, ".....oX......oX." }, { handSlap, 1, "....X.......X..o" },
        { temple5, 2, "X.......o......." }, { temple4, 2, "..X......o......" }, { templeBlock, 2, "...X..o...X....." }, { temple2, 2, ".....X......X..." }, { temple1, 2, ".......X......X." },
        { talkingDrum, 4, "........X.....X." }, { castanets, 4, "..o.o.oo..o.o.oo" }, { tin, 5, "....X.......X..." }, { coconut, 5, "X.oX..o.X.oX..o." } };
    const double start = 2.3, bpm = 108, each = bpm / 60 * 4 / 48000; const int turns = 7, first = (int) (start * 48000), last = first + (int) (turns * 16 / each), n = last + 48000 * 4;
    const double knocks[] { .1, .47, .84 };
    for (int i = 0; i < n; ++i)
    {
        for (double k : knocks) if (i == (int) (k * 48000)) e.on (door, .85, s);
        if (i >= first && i < last) Barrel::turn ((i - first) * each, each, 1, 16, .12, [&] (int, int place) { const int turn = (int) ((i - first) * each / 16 + 1e-6); for (auto& r : rows) if (turn >= r.turn && r.pegs[place] != '.') e.on (r.kind, r.pegs[place] == 'X' ? .8 : .4, s); });
        if (i == last) { e.on (greatDrum, .95, s); e.on (claves, .7, s); } if (i == last + 62000) e.on (door, .8, s);      // and one more knock
        const auto p = e.next (s); const float v[2] { (float) p.left, (float) p.right }; std::fwrite (v, 4, 2, f);
    }
    std::fclose (f);
}
