#!/usr/bin/env python
from multiprocessing import process
from random import randint
from pydantic import BaseModel
from crewai.flow import Flow, listen, start


from yt_suggester.crews.yt_suggester.yt_suggester import YtSuggester
from typing import List


class YTVideo(BaseModel):
    title: str = ""
    views: int = 0
    description: str = ""
    link: str = ""

class YTVideosList(BaseModel):
    channel_name: str
    videos: list[YTVideo]

class YTState(BaseModel):
    topic: str | None = ""
    channel_list: List = []
    yt_list: list[YTVideosList] = []
    
class YTFlow(Flow[YTState]):
    @start()
    def pre_process_yt_channels(self): 
        """Runs channel search for each channel"""
        print("Doing pre-processing")
        # self.state.topic = inputs.topic 
        # self.state.channel_list.extend(inputs.channel_list) 
        
        print(self.state)

        return self.state.channel_list

    @listen(pre_process_yt_channels)
    def search_yt_channels(self, channel_list):
        """Using tool to get the best videos and get structured output"""
        
        print(channel_list)
        for ch in channel_list:
            result = (
                YtSuggester()
                .crew()
                .kickoff(inputs={"channel_name": ch, "topic": self.state.topic})
            )
            if result.pydantic:
                print(f"Pydantic Output: {result.pydantic}")
                self.state.yt_list.append(result.pydantic)
            else: 
                pass
        return self.state.yt_list
    
    @listen(search_yt_channels)
    def save_vidoes_list(self, yt_list):
        if self.state.yt_list:
            print("Saving list")
            output = ""
            with open("list.txt", "w") as f:
                for vlist in self.state.yt_list: 
                    output += "channel:" + vlist.channel_name+"\n\n" 
                    for v in vlist.videos: 
                        output += "title:" + v.title + "\n\n"
                        output += "views:" + str(v.views) + "\n\n"
                        output += "description:" + v.description + "\n\n"
                        output += "link:" + v.link+ "\n\n"
                f.write(output)


def kickoff():
    yt_flow = YTFlow()
    # yt_flow.kickoff(inputs={"channel_list": ["@mitocw", "@stanfordonline", "@BerkeleyEECS", "@CMU-Online"], "topic": "machine learning"})
    yt_flow.kickoff(inputs={"channel_list": ["@mitocw"], "topic": "machine learning"})


if __name__ == "__main__":
    kickoff()

