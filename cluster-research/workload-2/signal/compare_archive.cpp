#include <algorithm>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

struct Measurement {
    double time;
    double uncertainty;
};


// Organiser-supplied historical clock alignment.
// The historical recording has an independent time origin.
double historical_phase(
    const std::vector<Measurement>& archive,
    double period,
    double duration
) {
    int best_count = -1;
    double best_error = 1e100;
    double best_phase = 0.0;

    for (double phase = 0.0; phase < period; phase += 0.1) {
        std::vector<double> predictions;

        for (double t = phase; t <= duration; t += period)
            predictions.push_back(t);

        std::vector<bool> used(predictions.size(), false);
        int count = 0;
        double total_error = 0.0;

        for (const auto& record : archive) {
            int nearest = -1;
            double smallest = record.uncertainty;

            for (size_t i = 0; i < predictions.size(); ++i) {
                if (used[i]) continue;

                double error = std::abs(predictions[i] - record.time);

                if (error <= smallest) {
                    nearest = static_cast<int>(i);
                    smallest = error;
                }
            }

            if (nearest >= 0) {
                used[nearest] = true;
                ++count;
                total_error += smallest;
            }
        }

        if (count > best_count ||
            (count == best_count && total_error < best_error)) {
            best_count = count;
            best_error = total_error;
            best_phase = phase;
        }
    }

    return best_phase;
}

int main(int argc, char** argv) {
    if (argc != 5) {
        std::cerr
            << "Usage: compare_archive ARCHIVE_CSV PERIOD PHASE OUTPUT_CSV\n";
        return 1;
    }

    std::ifstream input(argv[1]);
    if (!input) {
        std::cerr << "Cannot open historical archive\n";
        return 1;
    }

    std::string line;
    std::getline(input, line);

    std::vector<Measurement> archive;

    while (std::getline(input, line)) {
        std::stringstream row(line);
        std::string id, time, uncertainty;

        std::getline(row, id, ',');
        std::getline(row, time, ',');
        std::getline(row, uncertainty, ',');

        if (time.empty() || uncertainty.empty()) continue;

        archive.push_back({
            std::stod(time),
            std::stod(uncertainty)
        });
    }

    const double period = std::stod(argv[2]);
    const double observation_phase = std::stod(argv[3]);
    const double duration = 600.0;

    if (period <= 0 || observation_phase < 0 ||
        observation_phase >= period) {
        std::cerr << "Invalid recurrence hypothesis\n";
        return 1;
    }

    const double phase = historical_phase(
        archive, period, duration
    );

    // TODO 1:
    // Generate predicted event times between 0 and duration
    // using the supplied period and phase.
    std::vector<double> predicted;
    for (double t = phase; t <= duration; t += period) {
        predicted.push_back(t);
    }

    // TODO 2:
    // Match predicted events to archived measurements.
    // A match must fall within the measurement's uncertainty.
    // Each archived measurement may be matched at most once.
    int matched = 0;
    double total_error = 0.0;
    std::vector<bool> used(predicted.size(), false);
    for (const auto& record : archive) {
        int nearest = -1;
        double smallest = record.uncertainty;
        for (size_t i = 0; i < predicted.size(); ++i) {
            if (used[i]) continue;
            double error = std::abs(predicted[i] - record.time);
            if (error <= smallest) {
                nearest = static_cast<int>(i);
                smallest = error;
            }
        }
        if (nearest >= 0) {
            used[nearest] = true;
            ++matched;
            total_error += smallest;
        }
    }

    // TODO 3:
    // Calculate:
    // - archive coverage: matched / archive.size()
    // - prediction precision: matched / predicted.size()
    // - mean absolute timing error: total_error / matched
    //
    // Handle zero denominators safely.
    double match_fraction = archive.empty()
        ? 0.0
        : static_cast<double>(matched) / archive.size();
    double prediction_precision = predicted.empty()
        ? 0.0
        : static_cast<double>(matched) / predicted.size();
    double mean_error = matched > 0
        ? total_error / matched
        : 0.0;

    // STUDENT CHECKPOINT:
    // Change this to true only after completing TODOs 1, 2 and 3.
    const bool implementation_complete = true;

    if (!implementation_complete) {
        std::cerr << "INCOMPLETE: Finish the three comparison TODOs "
                     "before running your archive comparison.\\n";
        return 2;
    }

    std::ofstream output(argv[4]);
    if (!output) {
        std::cerr << "Cannot write comparison output\n";
        return 1;
    }

    output << "period,phase,predicted,archived,matched,"
              "match_fraction,prediction_precision,mean_error_seconds,observation_phase_seconds\n";

    output << std::fixed << std::setprecision(4)
           << period << "," << phase << ","
           << predicted.size() << ","
           << archive.size() << ","
           << matched << ","
           << match_fraction << ","
           << prediction_precision << ","
           << mean_error << "," << observation_phase << "\n";

    std::cout << "PASS: Archive comparison written to "
              << argv[4] << "\n";
}
