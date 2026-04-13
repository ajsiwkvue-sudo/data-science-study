def moveDisc(discCnt, fromBar, toBar, viaBar):
    if disCnt == 1:
        print(f'{discCnt}disc를 {fromBar}에서 {toBar}(으)로 이동!')

    else:
        moveDisc(discCnt - 1, fromBar, viaBar, toBar)
        print(f'{discCnt}disc를 {fromBar}에서 {toBar}(으)로 이동!')
        moveDisc(discCnt -1, viaBar, toBar, fromBar)