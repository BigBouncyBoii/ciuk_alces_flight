#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <vector>

int main(int argc, char* argv[]) {
    if (argc != 5) {
        std::cerr << "Usage: detect_candidates INPUT OUTPUT BAND THRESHOLD\n";
        return 1;
    }

    constexpr int ROWS = 512;
    constexpr int SAMPLES = 60000;
    constexpr int BIN = 100;
    constexpr int BINS = SAMPLES / BIN;

    int band = std::atoi(argv[3]);
    double threshold = std::atof(argv[4]);

    if (band < 0 || band >= 8 || threshold <= 0) {
        std::cerr << "Invalid detection parameters\n";
        return 1;
    }

    std::ifstream input(argv[1], std::ios::binary);
    std::ofstream output(argv[2]);

    if (!input || !output) {
        std::cerr << "Cannot open input or output\n";
        return 1;
    }

    output << "band,channel,frequency_mhz,time_seconds,score\n";

    std::vector<float> samples(SAMPLES);
    std::vector<double> bins(BINS);
    int detections = 0;

    for (int row = 0; row < ROWS; ++row) {
        if (!input.read(
            reinterpret_cast<char*>(samples.data()),
            SAMPLES * sizeof(float))) {
            std::cerr << "Incomplete input band\n";
            return 1;
        }

        for (int b = 0; b < BINS; ++b) {
            double sum = 0.0;
            for (int t = 0; t < BIN; ++t)
                sum += samples[b * BIN + t];
            bins[b] = sum / BIN;
        }

        double mean = 0.0;
        for (double value : bins)
            mean += value;
        mean /= BINS;

        double variance = 0.0;
        for (double value : bins)
            variance += (value - mean) * (value - mean);
        double sigma = std::sqrt(variance / BINS);

        if (sigma < 1e-12)
            continue;

        for (int b = 1; b < BINS - 1; ++b) {
            double score = (bins[b] - mean) / sigma;

            // TODO 1: Determine whether this bin is a local maximum.
            // Compare bins[b] with its immediate neighbours.
            bool local_peak = (bins[b] > bins[b - 1]) && (bins[b] > bins[b + 1]);

            // TODO 2: Apply the detection threshold.
            // A candidate must be both a local peak and sufficiently strong.
            bool candidate = local_peak && (score >= threshold);

            if (candidate) {

                int channel = band * ROWS + row;
                double frequency = 1400.0 + channel * 0.00625;

                output << band << ','
                       << channel << ','
                       << frequency << ','
                       << b << ','
                       << score << '\n';

                ++detections;
            }
        }
    }

    std::cout << "PASS: Band " << band
              << " | candidate cells " << detections << '\n';

    return 0;
}
