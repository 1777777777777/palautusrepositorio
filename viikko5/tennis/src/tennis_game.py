class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.score1 = 0
        self.score2 = 0


    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.score1 += 1
        elif player_name == self.player2_name:
            self.score2 += 1


    def get_score(self):
        if self.score1 == 0 and self.score2 == 0:
            return "Love-All"
            
        if self.score1 == 1 and self.score2 == 1:
            return "Fifteen-All"
        
        if self.score1 == 2 and self.score2 == 2:
           return "Thirty-All"

        if self.score1 == self.score2 and (self.score1 >= 3 or self.score2 >= 3):
            return "Deuce"


        if self.score1 >= 4 or self.score2 >= 4:
            if self.score1 >= self.score2:
                if self.score1 - self.score2 == 1:
                    return "Advantage player1"
                else:
                    return "Win for player1"

            if self.score1 <= self.score2:
                if self.score1 - self.score2 == -1:
                    return "Advantage player2"
                else:
                    return "Win for player2"


        if self.score1 == 0:
            if self.score2 == 1:
                return "Love-Fifteen"
            if self.score2 == 2:
                return "Love-Thirty"
            if self.score2 == 3:
                return "Love-Forty"

        if self.score1 == 1:
            if self.score2 == 0:
                return "Fifteen-Love"
            if self.score2 == 2:
                return "Fifteen-Thirty"
            if self.score2 == 3:
                return "Fifteen-Forty"

        if self.score1 == 2:
            if self.score2 == 0:
                return "Thirty-Love"
            if self.score2 == 1:
                return "Thirty-Fifteen"
            if self.score2 == 3:
                return "Thirty-Forty"

        if self.score1 == 3:
            if self.score2 == 0:
                return "Forty-Love"
            if self.score2 == 1:
                return "Forty-Fifteen"
            if self.score2 == 2:
                return "Forty-Thirty"
