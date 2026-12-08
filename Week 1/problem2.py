from dataclasses import dataclass

@dataclass
class Campaign:
    is_draft: bool
    is_published: bool
    is_paused: bool
    has_platform_id: bool
    platform_id: str | None = None

def status(c: Campaign) -> str:
    if c.is_draft:
        return "Draft"
    if c.is_paused:
        return f"Paused ({c.platform_id})"
    return f"Live ({c.platform_id})"

bad1 = Campaign(is_draft=True, is_published=True, is_paused=False, has_platform_id=False)
bad2 = Campaign(is_draft=False, is_published=True, is_paused=True, has_platform_id=False, platform_id=None)

print(status(bad1))
print(status(bad2))
# the 1st is Wrong because It is draft and it published at the same time
# the 2nd is wrong because It is published but it do not have the platform ID
# In both cases out code will let it happen which will give us the Wrong output As we have
# allowed user to give Bad input


# Solution to it is
# pyright: strict
# from dataclasses import dataclass
# from typing import Literal , assert_never

# @dataclass(frozen=True)
# class Draft:
#     kind: Literal["draft"] = "draft"

# @dataclass(frozen=True)
# class Published:
#     publish_id : int
#     kind: Literal["published"] = "published"

# @dataclass(frozen=True)
# class Paused:
#     publish_id : int
#     kind: Literal["paused"]="paused"

# Status = Draft | Published | Paused

# def campaign(c : Status) -> str:
#     match c:
#         case Draft():
#             return "The Campaign is Still in the draft"

#         case Published(publish_id=p):
#             return f"The campaign with Id : ({p}) is published." 

#         case Paused(publish_id=p):
#             return f"The campaign with Id : ({p}) is paused."

#         case _ as unreachable:
#             assert_never(unreachable)

# a = campaign(Draft())
# b = campaign(Published())

# print(a) #this will be good
# print(b) #As we can see python gave us an Red line under b
# #And as i have pyright in the terminal after running pyright problem2.py it gave the error
# #that Argument is missing parameter