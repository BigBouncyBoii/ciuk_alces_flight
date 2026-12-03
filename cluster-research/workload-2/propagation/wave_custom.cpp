#include <algorithm>
#include <cmath>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

int main(int argc, char* argv[]) {
    if (argc != 5) {
        std::cerr << "Usage: ./wave_custom building|open|ridge A|B|C 1|2|4 8|12|16\\n";
        return 1;
    }

    const int scale = std::stoi(argv[3]);
    const int pulse_width = std::stoi(argv[4]);

    if (pulse_width != 8 && pulse_width != 12 && pulse_width != 16) {
        std::cerr << "Pulse width must be 8, 12 or 16\\n";
        return 1;
    }
    if (scale != 1 && scale != 2 && scale != 4) {
        std::cerr << "Scale must be 1, 2 or 4\n";
        return 1;
    }

    const int nx = 200 * scale;
    const int ny = 150 * scale;
    const int steps = 800 * scale;
    constexpr double courant = 0.4;
    constexpr double pi = 3.141592653589793;
    if (argc != 5 ||
        (std::string(argv[1]) != "building" &&
         std::string(argv[1]) != "open" &&
         std::string(argv[1]) != "ridge") ||
        (std::string(argv[2]) != "A" &&
         std::string(argv[2]) != "B" &&
         std::string(argv[2]) != "C")) {
        std::cerr << "Usage: ./wave-scaled building|open|ridge A|B|C [scale: 1|2|4]\n";
        return 1;
    }

    const bool use_building = std::string(argv[1]) == "building";

    const int source_x = 40 * scale;
    const int source_y =
        std::string(argv[2]) == "A" ? 75 * scale :
        std::string(argv[2]) == "B" ? 35 * scale : 115 * scale;
    const int receiver_x = 160 * scale;
    const int receiver_y = 75 * scale;

    std::vector<double> previous(nx * ny, 0.0);
    std::vector<double> current(nx * ny, 0.0);
    std::vector<double> next(nx * ny, 0.0);

    auto index = [nx](int x, int y) {
        return y * nx + x;
    };

    std::ofstream receiver("receiver.csv");
    receiver << "step,amplitude\n";

    double peak_amplitude = -1.0;
    int peak_step = -1;
    std::vector<double> peak_field;

    for (int t = 0; t < steps; ++t) {
        for (int y = 1; y < ny - 1; ++y) {
            for (int x = 1; x < nx - 1; ++x) {
                int i = index(x, y);

                double laplacian =
                    current[index(x + 1, y)] +
                    current[index(x - 1, y)] +
                    current[index(x, y + 1)] +
                    current[index(x, y - 1)] -
                    4.0 * current[i];

                // Sponge layer: damp waves approaching grid edges.
                const int sponge_width = 25 * scale;
                constexpr double max_damping = 0.08;

                int distance = std::min(
                    std::min(x, nx - 1 - x),
                    std::min(y, ny - 1 - y)
                );

                double damping = 0.0;
                if (distance < sponge_width) {
                    double fraction =
                        double(sponge_width - distance) / sponge_width;
                    double base_damping = max_damping * fraction * fraction;
                    damping = 1.0 - std::pow(1.0 - base_damping, 1.0 / scale);
                }

                next[i] = (2.0 - damping) * current[i]
                        - (1.0 - damping) * previous[i]
                        + courant * courant * laplacian;
            }
        }

        // Idealised reflecting control building.
        // The wave field is constrained to zero inside the obstacle.
        if (use_building) {
            for (int y = 60 * scale; y <= 90 * scale; ++y) {
                for (int x = 90 * scale; x <= 110 * scale; ++x) {
                    next[index(x, y)] = 0.0;
                }
            }
        }

        // Idealised terrain ridge: solid, sloping obstruction.
        if (std::string(argv[1]) == "ridge") {
            for (int x = 95 * scale; x <= 125 * scale; ++x) {
                int ridge_top = 45 * scale + (x - 95 * scale) / 2;
                for (int y = ridge_top; y <= 105 * scale; ++y) {
                    next[index(x, y)] = 0.0;
                }
            }
        }

        // Short Gaussian-modulated wave pulse.
        double envelope = std::exp(
            -std::pow((t - 35.0 * scale) / (pulse_width * scale), 2.0)
        );
        double pulse = envelope * std::sin(2.0 * pi * t / (16.0 * scale));
        // Fixed physical source footprint across resolutions.
        // Gaussian excitation centred on the transmitter.
        const double source_sigma = 2.0 * scale;
        const int source_radius = 6 * scale;

        for (int dy = -source_radius; dy <= source_radius; ++dy) {
            for (int dx = -source_radius; dx <= source_radius; ++dx) {
                const int x = source_x + dx;
                const int y = source_y + dy;

                if (x <= 0 || x >= nx - 1 || y <= 0 || y >= ny - 1)
                    continue;

                const double r2 = double(dx * dx + dy * dy);
                const double weight =
                    std::exp(-r2 / (2.0 * source_sigma * source_sigma));

                next[index(x, y)] +=
                    pulse * weight / (scale * scale);
            }
        }

        // Fixed-zero boundaries for this initial prototype.
        for (int x = 0; x < nx; ++x) {
            next[index(x, 0)] = 0.0;
            next[index(x, ny - 1)] = 0.0;
        }
        for (int y = 0; y < ny; ++y) {
            next[index(0, y)] = 0.0;
            next[index(nx - 1, y)] = 0.0;
        }

        receiver << t << ","
                 << next[index(receiver_x, receiver_y)] << "\n";

        // Retain the field at the strongest receiver measurement.
        double amplitude = std::abs(next[index(receiver_x, receiver_y)]);
        if (amplitude > peak_amplitude) {
            peak_amplitude = amplitude;
            peak_step = t;
            peak_field = next;
        }

        previous.swap(current);
        current.swap(next);
    }

    std::ofstream snapshot("wavefield.csv");
    for (int y = 0; y < ny; ++y) {
        for (int x = 0; x < nx; ++x) {
            if (x > 0) snapshot << ",";
            snapshot << peak_field[index(x, y)];
        }
        snapshot << "\n";
    }

    std::ofstream metadata("snapshot-step.txt");
    metadata << peak_step << "\n";

    std::cout << "Peak receiver step: " << peak_step << "\n";

    std::cout << "Simulation complete: " << steps
              << " time steps\n";
    std::cout << "Receiver measurements: receiver.csv\n";
}
