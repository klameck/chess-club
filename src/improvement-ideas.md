# Improvement ideas from discussions (17.11.)
Bitboard with all (pseudo) legal moves (i.e. all fields marked where e.g. white could move to) then check against board of king moves

maybe use masks instead of magic bit boards when using numba (Ulfs solution)

## Task for next week
improve, first minmax or alpha-beta search implementation

## Notes on numba
use unsigned int for board to use full range


Board optimization
- numba reinhauen
- ray attack sache
- check zuerst
- get legal moves verbessern

Search
- iterative deepening

implement yield move rather than all move generation 
sliding moves as bit operations
Staged move generation (first generate captures, then killer moves, quiet moves)
    - using masks?
    - different when in check / not in check
quiescence search

