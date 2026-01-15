# this is a super easy problem I just got caught on stupid bugs cause I'm out of practice
#
# DO NOT use the same iterator variable in nested for loops. it does NOT shadow in python,
#   it fucks everything up
#
# also note that they want blank spaces added at the end of lines of length 1 and the last line
#   which is stupid
#
# be careful with slices and negative indexing
#
# remember that there are len(line) - 1 spaces -- only spaces between words

class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:
        lines = []
        lengths = []
        line = []
        length = 0
        for word in words:
            if len(word) + length + len(line) <= maxWidth:
                line.append(word)
                length += len(word)
            else: 
                lines.append(line)
                lengths.append(length)
                line = [word]
                length = len(word)
        lines.append(line)
        lengths.append(length)

        # add spaces 
        lines[-1] = " ".join(lines[-1])
        lines[-1] += " " * (maxWidth - len(lines[-1]))
        for i, line in enumerate(lines[0:-1]):
            if len(line) == 1:
                lines[i] = line[0]
                lines[i] += " " * (maxWidth - len(lines[i]))
            else:
                length = lengths[i]
                spaces = maxWidth - length
                every = math.floor(spaces / (len(line) - 1))
                extra = spaces - (every * (len(line) - 1))
                new_line = line[0]
                for j in range(1, len(line)):
                    if j <= extra:
                        new_line += " "
                    new_line += every * " "
                    new_line += line[j]
                lines[i] = new_line
        
        return lines


