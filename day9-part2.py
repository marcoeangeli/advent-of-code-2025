class Range:
    def __init__(self, coord, left, right):
        self.coord = coord
        self.right = right
        self.left = left

    @classmethod
    def safe_build(cls, coord, left, right):
        new_range = Range(coord, left, right)

        if not new_range.coord_matches(coord):
            return None

        return new_range

    @classmethod
    def assert_build(cls, coord, left, right):
        new_range = Range.safe_build(coord, left, right)

        if new_range is None:
            raise ValueError("Tried to build an invalid range")

        return new_range

    def coord_matches(self, coord):
        return self.left <= coord[0] and coord[0] <= self.right

    def calculate_area(self, coord):
        if not self.coord_matches(coord):
            raise ValueError(
                "Tried to calculate area on a coord that does not match the range"
            )

        width = abs(self.coord[0] - coord[0]) + 1
        height = abs(self.coord[1] - coord[1]) + 1

        return width * height

    def __str__(self):
        return f"{self.coord}: {self.left} <--> {self.right}"


class Edge:
    def __init__(self, left_coord, right_coord):
        self.left_coord = left_coord
        self.right_coord = right_coord

    @property
    def coords(self):
        return [self.left_coord, self.right_coord]

    @property
    def left(self):
        return self.left_coord[0]

    @property
    def right(self):
        return self.right_coord[0]

    @property
    def vertical(self):
        return self.left_coord[1]

    def __str__(self):
        return f"{self.left} <--{self.vertical}--> {self.right}"


class Solution:
    def __init__(self):
        self.coordinates = sorted(self._parse_input(), key=lambda x: (x[1], x[0]))

    def _parse_input(self):
        coordinates = []
        with open("day9-input.txt", "r") as f:
            lines = f.readlines()
            for line in lines:
                parts = line.split(",")
                coordinate = (int(parts[0]), int(parts[1]))

                coordinates.append(coordinate)

        return coordinates

    def get_matching_ranges_for_coord(self, coord, ranges: list[Range]) -> list[Range]:
        return [r for r in ranges if r.coord_matches(coord)]

    def get_lowest_vertical(self, edges_by_vertical):
        keys = edges_by_vertical.keys()

        if len(keys) > 0:
            return min(keys)

        return None

    def get_edges_by_vertical(self) -> dict[int, list[Edge]]:
        edges_by_vertical = {}

        for i in range(0, len(self.coordinates) - 1, 2):
            left_coord, right_coord = self.coordinates[i], self.coordinates[i + 1]

            assert left_coord[1] == right_coord[1]
            assert left_coord[0] < right_coord[0]

            vertical = left_coord[1]

            if vertical not in edges_by_vertical:
                edges_by_vertical[vertical] = []

            edge = Edge(left_coord, right_coord)
            edges_by_vertical[vertical].append(edge)

        return edges_by_vertical

    def run(self):
        max_area = -1

        active_ranges: list[Range] = []
        edges_by_vertical = self.get_edges_by_vertical()

        current_vertical = self.get_lowest_vertical(edges_by_vertical)
        while current_vertical is not None:
            edges = edges_by_vertical.pop(current_vertical)

            flat_coords = [c for edge in edges for c in edge.coords]

            # Before we modify the active ranges, let's calcuate the area
            for coord in flat_coords:
                matching_ranges = self.get_matching_ranges_for_coord(
                    coord, active_ranges
                )

                for r in matching_ranges:
                    area = r.calculate_area(coord)
                    max_area = max(max_area, area)

            # Now we can do the book keeping of updating the active ranges
            for edge in edges:
                left_coord, right_coord = edge.coords

                left_matching_ranges = self.get_matching_ranges_for_coord(
                    left_coord, active_ranges
                )
                right_matching_ranges = self.get_matching_ranges_for_coord(
                    right_coord, active_ranges
                )

                left_cross_matches = [
                    r for r in left_matching_ranges if left_coord[0] < r.coord[0]
                ]
                right_cross_matches = [
                    r for r in right_matching_ranges if right_coord[0] > r.coord[0]
                ]

                if len(left_cross_matches) > 0 or len(right_cross_matches) > 0:
                    # This is the case if this is a closing edge

                    active_ranges_copy = active_ranges[:]
                    for active_range in active_ranges_copy:
                        #   ----
                        # --------
                        if (
                            edge.left <= active_range.left
                            and active_range.right <= edge.right
                        ):
                            active_ranges.remove(active_range)

                        #       ----
                        # --------
                        elif (
                            edge.left <= active_range.left
                            and edge.right < active_range.right
                            and active_range.left <= edge.right
                        ):
                            active_range.left = edge.right

                        # ----
                        #   --------
                        elif (
                            active_range.left < edge.left
                            and active_range.right <= edge.right
                            and edge.left <= active_range.right
                        ):
                            active_range.right = edge.left

                        if not active_range.coord_matches(active_range.coord):
                            active_ranges.remove(active_range)
                else:
                    union_coords = [
                        r.coord for r in left_matching_ranges + right_matching_ranges
                    ] + [left_coord, right_coord]
                    union_xs = [c[0] for c in union_coords]

                    left = min(union_xs)
                    right = max(union_xs)

                    left_range = Range.assert_build(left_coord, left, right)
                    right_range = Range.assert_build(right_coord, left, right)

                    active_ranges.extend([left_range, right_range])

            current_vertical = self.get_lowest_vertical(edges_by_vertical)

        return max_area


print(Solution().run())
