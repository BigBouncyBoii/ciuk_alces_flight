#include <algorithm>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

struct Hypothesis {
    double score;
    double period;
    double phase;
    int matched;
    int predicted;
};

int main(int argc, char** argv) {
    if (argc != 5) {
        std::cerr << "Usage: recurrence_search CSV MIN_PERIOD MAX_PERIOD OUTPUT\n";
        return 1;
    }

    std::ifstream input(argv[1]);
    if (!input) {
        std::cerr << "Cannot open candidate CSV\n";
        return 1;
    }

    std::string line;
    std::getline(input, line);

    std::vector<double> events;
    while (std::getline(input, line)) {
        std::stringstream row(line);
        std::string time, strength;
        std::getline(row, time, ',');
        std::getline(row, strength, ',');
        if (time.empty() || strength.empty()) continue;
        if (std::stod(strength) >= 0.5)
            events.push_back(std::stod(time));
    }

    if (events.empty()) {
        std::cerr << "No strong candidate events\n";
        return 1;
    }

    const double minPeriod = std::stod(argv[2]);
    const double maxPeriod = std::stod(argv[3]);
    const double duration = 600.0;
    const double tolerance = 3.0;

    std::vector<Hypothesis> results;

    for (double period = minPeriod; period <= maxPeriod + 1e-8; period += 0.25) {
        for (double phase = 0; phase < period; phase += 0.5) {
            int predicted = 0;
            int matched = 0;

            for (double t = phase; t < duration; t += period) {
                ++predicted;
                bool found = false;
                for (double event : events) {
                    if (std::abs(event - t) <= tolerance) {
                        found = true;
                        break;
                    }
                }
                if (found) ++matched;
            }

            double precision = double(matched) / predicted;
            double recall = double(matched) / events.size();
            // Reward agreement while penalising excessive predictions.
            // A hypothesis must explain multiple independent events.
            double score = (precision + recall > 0)
                ? 2.0 * precision * recall / (precision + recall)
                : 0.0;

            if (matched < 4)
                score = 0.0;

            score *= std::min(1.0, period / 60.0);

            results.push_back({score, period, phase, matched, predicted});
        }
    }

    std::sort(results.begin(), results.end(),
        [](const Hypothesis& a, const Hypothesis& b) {
            return a.score > b.score;
        });

    std::ofstream output(argv[4]);
    output << "score,period,phase,matched,predicted\n";
    for (size_t i = 0; i < std::min(size_t(50), results.size()); ++i) {
        const auto& h = results[i];
        output << std::fixed << std::setprecision(4)
               << h.score << "," << h.period << "," << h.phase
               << "," << h.matched << "," << h.predicted << "\n";
    }

    std::cout << "PASS: Evaluated recurrence hypotheses; wrote "
              << output.tellp() << " bytes\n";
}
