class TimeMap:

    def __init__(self):
        # {
        #     "name": [(timestamp, value)]
        # }
        # {
        #     "alice": [(1, "happy"), (3, "sad"), (10, "joyous")]
        # }

        #get the timestamps 
        #timestamp = 5
        self.time_map = {}
            

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.time_map:
            self.time_map[key] = []
        self.time_map[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        #return the latest prev_timestamp BEFORE timestamp
        if key not in self.time_map:
            return ""
        all_timestamps = self.time_map[key]
        l, r = 0, len(all_timestamps)-1
        candidate = ""
        while l <= r:
            m = (l+r)//2
            if all_timestamps[m][0] == timestamp:
                return all_timestamps[m][1]
            if all_timestamps[m][0] < timestamp:
                candidate = all_timestamps[m][1]
                l = m + 1
            else:
                r = m - 1

        return candidate
        
        
