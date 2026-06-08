# ---------------- imports ---------------- #
import winsound

# ---------------- constants ---------------- #
WORK_DURATION = 25
SHORT_BREAK_DURATION = 15
LONG_BREAK_DURATION = 20

# ---------------- functionality ---------------- #
class Pomodoro:
    def __init__(self):
        self.work_duration = WORK_DURATION * 60
        self.short_break_duration = SHORT_BREAK_DURATION * 60
        self.long_break_duration = LONG_BREAK_DURATION * 60

        self.is_running = False
        self.completed_intervals = 0
        self.current_duration = self.work_duration
        self.current_state = 'work'

    def pomodoro_start(self):
        self.is_running = True

    def pomodoro_pause(self):
        if self.is_running:
            self.is_running = False

    def pomodoro_reset(self):
        self.is_running = False
        self.completed_intervals = 0
        self.current_duration = self.work_duration
        self.current_state = 'work'

    def pomodoro_get_time(self):
        return self.current_duration

    def tick(self):
        if not self.is_running:
            return False
        if self.current_duration > 0:
            self.current_duration -= 1 #create method that subtracks 1 sec from self.current_duration then use window after(1000, ...)
            return False
        else:
            self.switch_states()
            return True

    def switch_states(self):

        if self.current_state == 'work':
            self.completed_intervals += 1

            if self.completed_intervals % 4 == 0:
                self.current_state = 'long break'
                self.current_duration = self.long_break_duration
                winsound.PlaySound("SystemHand", winsound.SND_ASYNC)
            else:
                self.current_state = 'short break'
                self.current_duration = self.short_break_duration
                winsound.PlaySound("SystemQuestion", winsound.SND_ASYNC)
        else:
            self.current_state = 'work'
            self.current_duration = self.work_duration
            winsound.PlaySound("SystemExclamation", winsound.SND_ASYNC)