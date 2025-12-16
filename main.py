import json

width = 10
height = 8
input_file = "frames.txt"
output_file = "bad_apple.yaml"

def find_min(a):
    _min = min(a)
    _max = max(a)

    str0 = f"[{','.join(map(str, a))}]"
    str1 = f"{_min}+[{','.join(str(c - _min) for c in a)}]"
    str2 = f"{_max}-[{','.join(str(_max - c) for c in a)}]"
    return min([str0,str1,str2], key=len).replace("[0,0,0,0,0,0,0,0]","Z")

def brack(s, b):
    return s if not b else f"[{s}]"

frame_count = 0
total = []
current = "[zeros(8)"
current_state = [0] * 8
current_letter = ord("A")
total_letters = ["A0"]

raw_states = json.load(open(input_file, "r"))
for i, state in enumerate(raw_states):
    change = [x ^ y for x, y in zip(current_state, state)]
    current_state = state
    
    s = find_min(change)
    new_current = f"{current},{brack(s, "concat" in current)}"
    if len(f"{new_current}{",1)" if "concat" in new_current else "]"}\"") > 100 or i == len(raw_states) - 1:
        letter = chr(current_letter) + "0"  # apparently E is a reserved variable and im too lazy to filter out the reserved vars so im just tacking on a 0
        total.append(f"    - ${letter}: \"{current}{",1)" if "concat" in current else "]"}\"")
        if len(total) % 100 == 0:
            current_letter += 1
            letter = chr(current_letter) + "0"
            total_letters.append(letter)
            current = f"[{s}"
            # total.append(f"    - text_ready_go: 'Loading {round(100 * i / len(raw_states), 1)}%...'")   # lol this doesnt even show up so im not gonna include it
        else:
            letter = chr(current_letter) + "0"
            current = f"concat({letter},[{s}]"
    else:
        current = new_current
    
    frame_count += 1
    if frame_count % 500 == 0:
        print(f"Processed {frame_count} frames...")
    
with open(output_file, "w") as f:
    f.write(f"""
- before_game: ~
  do:
    - rule: '{{"sgProfile":[0,3],"lockDelay":[20000000,20000000,20000000],"gravityLvl":0,"ghost":0}}'

- at_time: 0.001
  do:
    - map_replace: mZmZmZkAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA==
    - text_ready_go: 'Please wait 5-20 seconds for this to load. Lag warning!'

- at_time: 0.5
  do:
    - text_ready_go: ''
    - $CNT: '0'
    - $Z: 'zeros(8)'
    - $STATE: 'zeros(8,10)'
{"\n".join(total)}
    - $A0: concat({",".join(total_letters)},1)
    - run: draw

- external: draw
  do:
    - $CNT: CNT+1
    - $LEN_CHECK: 'CNT-size(A0)[1]'
    - if:
        custom: LEN_CHECK>0
        then: finish
    - $temp: 'floor((resize(A0[CNT,range(1,8)],[8,1])*[[1,.5,.25,1/8,1/16,1/32,1/64,1/128,1/256,1/512]])%2)'
    - $STATE: xor(STATE,temp)+0
    - $temp: 'setBoard(concat(9*ones(1,10),zeros(11,10),8*STATE,1))'
    - map_add_top: AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA==
    - rtrig_time:
        then: draw
        when: 0.03

- external: finish
  do:
    - $FINISHED: '1'
    - if_then_success:
        custom: FINISHED=1""")
print(f"Done! Processed {frame_count} frames. Saved to {output_file}")