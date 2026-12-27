// Passing Clouds' own engine and presets: a swishing loop, a mouth, and one cloud. From this folder's parent, in an x64 Developer Command Prompt: cl /O2 /EHsc /std:c++17 /I "..\Passing Clouds\dsp" clips\clouds.cpp /Fo:build\ /Fe:build\clouds.exe, then build\clouds.exe
#include "Engine.h"
#include "Presets.h"
#include <cstdio>
#include <memory>
#include <string>
int main()
{
    const auto all = clouds::presets(); const int rate = 48000; std::vector<clouds::Pair> out;
    // Which, when it begins, and for how long its key is held.
    struct Turn { const char* name; double at, held, lasts; }; const Turn turns[] { { "Flowing", 0, 6.9, 8 }, { "Shushushu", 7.3, 3.48, 5 }, { "Shusher in the bubble", 11.3, 5.2, 8.5 }, { "One cloud", 18.3, 6, 6 } };
    for (auto& t : turns) for (auto& p : all) if (std::string (p.name) == t.name)
    {
        auto e = std::make_unique<clouds::Engine>(); e->prepare (rate); auto s = p.s; e->on (60, .85, s); const size_t from = (size_t) (t.at * rate), n = (size_t) (t.lasts * rate); if (out.size() < from + n) out.resize (from + n);
        for (size_t i = 0; i < n; ++i) { if (i == (size_t) (t.held * rate)) e->off (60, s); const auto v = e->next (s); out[from + i].left += v.left; out[from + i].right += v.right; }
    }
    FILE* f = std::fopen ("build/clouds.f32", "wb"); for (auto& v : out) { const float x[2] { (float) v.left, (float) v.right }; std::fwrite (x, 4, 2, f); } std::fclose (f);
}
