from collections import defaultdict
import heapq

class Twitter:

    def __init__(self):
        # maps users to their followers and users to their tweets
        self.users = defaultdict(set)
        self.tweets = defaultdict(list)
        self.t = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.t, tweetId))
        self.t += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        following = self.users[userId]
        # add self to following as you should see your posts too
        following.add(userId)
        # grab latest tweet from all followers by storing each of there last tweets in max heap
        latestTweets = []
        res = []
        for followeeId in following:
            # add latest tweet for each follower
            if self.tweets[followeeId]:
                t, tweetId = self.tweets[followeeId][-1]
                latestTweets.append((-t, tweetId, followeeId, len(self.tweets[followeeId])-1))
        # turn into max heap
        heapq.heapify(latestTweets)
        while len(res) < 10 and latestTweets:
            t, tweetId, followeeId, idx = heapq.heappop(latestTweets)
            res.append(tweetId)
            if idx > 0:
                t, tweetId = self.tweets[followeeId][idx - 1]
                heapq.heappush(latestTweets, (-t, tweetId, followeeId, idx - 1))
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.users[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.users[followerId].discard(followeeId)
