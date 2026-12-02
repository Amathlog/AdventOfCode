
#include "split.h"
#include <common/test_case.h>

#include <iostream>
#include <parser.h>
#include <path_utils.h>

constexpr bool s_verbose = false;

namespace Year2025
{
namespace Day08
{
class Solution : public ::AOCSolution
{
public:
    virtual bool SolvePartOne(const AOCResult& result, bool verbose) override;
    virtual bool SolvePartTwo(const AOCResult& result, bool verbose) override;
};

bool Solution::SolvePartOne(const AOCResult& result, bool verbose)
{
    std::vector<std::string> entries = AOCCommon::Split(result.input, "\n");

    return false;
}

bool Solution::SolvePartTwo(const AOCResult& result, bool verbose) { return false; }

} // namespace Day08
} // namespace Year2025

TEST_CASE("2025_Day08", "[2025]")
{
    SECTION("Example")
    {
        std::string entry =
            AOCCommon::ParseFile(AOCCommon::GetRootPath() / "solutions" / "2025" / "Day08" / "example.txt");
        AOCResult result(std::move(entry), "", "");

        Year2025::Day08::Solution solution;
        if (s_verbose)
        {
            std::cout << "Part 1:" << std::endl;
        }

        // REQUIRE(solution.SolvePartOne(result, s_verbose));

        if (s_verbose)
        {
            std::cout << "Part 2:" << std::endl;
        }

        // REQUIRE(solution.SolvePartTwo(result, s_verbose));
    }

    SECTION("Entry")
    {
        std::string entry =
            AOCCommon::ParseFile(AOCCommon::GetRootPath() / "solutions" / "2025" / "Day08" / "entry.txt");
        AOCResult result(std::move(entry), "", "");

        Year2025::Day08::Solution solution;
        if (s_verbose)
        {
            std::cout << "Part 1:" << std::endl;
        }

        // REQUIRE(solution.SolvePartOne(result, s_verbose));

        if (s_verbose)
        {
            std::cout << "Part 2:" << std::endl;
        }

        // REQUIRE(solution.SolvePartTwo(result, s_verbose));
    }
}
