# -*- coding: utf-8 -*-
"""Copy of MTB Ride Selector

"""

import json
import os
import random
import base64
import streamlit as st

FILE_NAME = "LocationList.json"

def load_locations():
  if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
      return sorted(json.load(file), key=str.lower)
  return sorted(["Blue Marsh", 
          "Birdsboro Preserve - North Side",
          "Birdsboro Preserve - South Side",
          "Ephrata -> Lititz Rail Trail",
          "Exeter River Trail -> Neversink",
          "Mt. Penn Preserve",
          "Raystown Lake",
          "Rider's Choice",
          "Schuykill River Trail",
          "Shillington / RDG Musem / SRT Loop",
          "St. Peter's Village",
          "White Clay Creek"
          ], key=str.lower)

def save_locations(locations):
    locations.sort(key=str.lower)
    with open(FILE_NAME, "w") as file:
      json.dump(locations, file, indent =4)


def set_background(image_file):
  with open(image_file, "rb") as f:
    data = f.read()
  encoded = base64.b64encode(data).decode()
  
  css = f"""
  <style>
  .stApp {{
      background-image: url("data:image/jpg;base64,{encoded}");
      background-size: cover;
      background-position: center;
      background-repeat: no-repeat;
      background-attachment: fixed;
  }}
  [data-testid="stHeader"] {{
      background: rgba(0, 0, 0, 0);
  }}
  [data-testid="stMainBlockContainer"] {{
      background-color: rgba(255, 255, 255, 0.55);
      padding: 2.5rem;
      border-radius: 15px;
      margin-top: 2rem;
      backdrop-filter: blur(0.6px);
  }}
  h1, h2, h3, label, [data-testid="stWidgetLabel"] p, [data-testid="stMarkdownContainer"] p, li {{
      color: black !important;
  }}
  .stButton button p, [data-testid="stAlert"] p {{
      color: white !important;
  }}
  [data-testid="stAlert"], [data-testid="stAlert"] > div, [role="alert"] {{
  background-color: rgba(0, 0, 0, 0.85) !important;
  border-radius: 10px;
  }}
  </style>
  """
  st.markdown(css, unsafe_allow_html=True)
     


def main():
  set_background("Background.jpg")
  st.title("MTB Ride Selector")

  if "exited" not in st.session_state:
    st.session_state.exited = False

  if st.session_state.exited:
    st.success("Enjoy Your Ride!")
    if st.button("Return to Menu"):
      st.session_state.exited = False
      st.rerun()
    st.stop()

  if "locations"not in st.session_state:
    st.session_state.locations = load_locations()

  #1. selector
  if st.button("Select Your Next Ride"):
    if st.session_state.locations:
        st.success(f"Your Next Ride Should be at: {random.choice(st.session_state.locations)}")
    else:
        st.warning("Your Location List is Empty!")

  st.divider()

#2. View Loc. List  
  if st.button("View Location List"):
    for loc in st.session_state.locations:
      st.write(f"- {loc}")

  st.divider()

#3. Add Loc.
  st.subheader("Add Location")
  new_loc = st.text_input("Enter Your New Location Name:", key = "add_loc_input").strip()
  if st.button("Add Location"):
    if new_loc:
        st.session_state.locations.append(new_loc)
        save_locations(st.session_state.locations)
        st.rerun()
    else:
        st.warning("Please Enter A Location Name!")


#4. Delete Loc.
  st.subheader("Remove Location")
  if st.session_state.locations:
     delete_loc = st.selectbox("Select Location to Delete", st.session_state.locations, key="del_loc_select")
     if st.button("Remove Location"):
      st.session_state.locations.remove(delete_loc)
      save_locations(st.session_state.locations)
      st.rerun()

#5 Exit Button
  if st.button("Exit"):
    st.session_state.exited = True
    st.rerun()    

if __name__ == "__main__":
    main()
