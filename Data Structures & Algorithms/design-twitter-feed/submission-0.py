from collections import defaultdict
import heapq

class Twitter:

    def __init__(self):
        # maps users to their friends list
        self.users = defaultdict(set)
        # maps posts to users
        self.posts = defaultdict(list)
        
        self.time = 0
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        # tweets at the end of each list for a user is the latest
        self.posts[userId].append((tweetId, self.time))
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        h = []
        # add the most recent post from each friend of the user
        followers = self.users[userId]
        followers.add(userId)
        for followerId in followers:
            if self.posts[followerId]:
                tweetId, time = self.posts[followerId][len(self.posts[followerId]) - 1]
                heapq.heappush(h, (-time, tweetId, followerId, len(self.posts[followerId]) - 1))

        res = []
        while len(res) < 10 and h:
            _, tweetId, followerId, idx = heapq.heappop(h)
            res.append(tweetId)
            if idx - 1 >= 0:
                tweetId, time = self.posts[followerId][idx - 1]
                heapq.heappush(h, (-time, tweetId, followerId, idx - 1))

        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        if followeeId != followerId and followeeId not in self.users[followerId]:
            self.users[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId != followerId and followeeId in self.users[followerId]:
            self.users[followerId].remove(followeeId)
