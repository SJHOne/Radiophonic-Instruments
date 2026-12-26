// The 1022 Oscillator's clip, from its own engine. Usage: tone file.f32 (48000, mono)
#include "Engine.h"
#include <cstdio>
using namespace bfo;
int main (int, char** v)
{
    Engine e; const double sr = 48000; e.prepare (sr); Params p; p.attenuator = 1; p.level = 0.6; std::vector<float> y;
    const auto run = [&] (double seconds) { for (int i = 0; i < (int) (seconds * sr); ++i) y.push_back ((float) e.next (p, 0, 0)); };
    // The motor turns the dial up and back.
    p.keys = Keys::play; p.gate = 0.03; e.noteOn (36, p); p.scan = true; p.scanTo = 2600; p.scanSeconds = 2.6; run (5.2); e.noteOff (36, p); p.scan = false; run (0.4);
    // Wobbled: slow and narrow, then faster and wider.
    p.source = Source::internal; p.shape = Shape::sine; p.rate = 5; p.deviation = 25; e.noteOn (69, p); run (1.6); p.deviation = 260; p.shape = Shape::sawUp; p.rate = 7; run (1.6); p.rate = 38; run (1.3); e.noteOff (69, p); run (0.4);
    // Keys, with the dial sliding between them.
    p.source = Source::off; p.deviation = 0; p.glide = 0.11; const int tune[] = { 57, 64, 62, 69, 67, 60, 65, 57 }; int last = -1;
    for (int n : tune) { e.noteOn (n, p); if (last >= 0) e.noteOff (last, p); last = n; run (n == 57 && y.size() > 14.5 * sr ? 1.2 : 0.42); }
    e.noteOff (last, p); run (0.3);
    FILE* f = std::fopen (v[1], "wb"); std::fwrite (y.data(), 4, y.size(), f); std::fclose (f);
}
