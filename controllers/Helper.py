
from pydoc import Helper
from sqlalchemy.orm import Session
from sqlalchemy import func, text
import os
import pyodbc
from fastapi import Depends, HTTPException, UploadFile
from datetime import datetime,UTC
from sqlalchemy import asc, String,create_engine
import smtplib
import json
import requests
from datetime import  timedelta, datetime,timezone as dt_timezone
from datetime import date,timedelta
import traceback
import shutil
from pathlib import Path
from sqlalchemy.exc import OperationalError, DBAPIError
import time
import ast
from urllib import request
from jinja2 import Template
import zipfile
import traceback
from zoneinfo import ZoneInfo
from email.utils import getaddresses


def data_fetch_multiple_set_dict_handler(query: str, db: Session, NoPrint: bool = None):

    if not NoPrint:
        print("====== Your Query ======")
        print(query)
        print("========================")

    try:
        result = db.execute(text(query))
        raw_cursor = result.cursor

        # -------- First Result Set (TotalCount) --------
        count_result = raw_cursor.fetchall()
        total_count = count_result[0][0] if count_result else 0

        # -------- Move to Next Result Set --------
        raw_cursor.nextset()
        # print(raw_cursor.description)
        if not raw_cursor.description:
            return []

        # -------- Second Result Set (Data) --------
        columns = [col[0] for col in raw_cursor.description]
        data_result = [
            dict(zip(columns, row))
            for row in raw_cursor.fetchall()
        ]

    except Exception as e:
        total_count = 0
        data_result = []
        

    if not NoPrint:
        print("Total Count:", total_count)
        print("Data Length:", len(data_result))

    return {
        "total": total_count,
        "result": data_result
    }