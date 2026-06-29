#!/usr/bin/env python3
"""모든 Phase를 통합하여 100일치 HTML 및 index.html을 생성하는 스크립트"""
import os, sys

# 현재 디렉토리를 path에 추가
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

from template import write_days, generate_index
from gen_phase1 import DAYS as DAYS1
from gen_phase2 import DAYS as DAYS2
from gen_phase3 import DAYS as DAYS3
from gen_phase4 import DAYS as DAYS4
from gen_phase5 import DAYS as DAYS5
from gen_phase6 import DAYS as DAYS6
from gen_phase7 import DAYS as DAYS7

ALL_DAYS = DAYS1 + DAYS2 + DAYS3 + DAYS4 + DAYS5 + DAYS6 + DAYS7

def main():
    print(f"총 {len(ALL_DAYS)}일치의 데이터가 준비되었습니다.")
    
    # 1. 100개의 개별 HTML 파일 생성
    print("개별 HTML 파일을 생성 중입니다...")
    write_days(ALL_DAYS, current_dir)
    
    # 2. 통합 index.html (목차) 생성
    print("통합 목차(index.html)를 생성 중입니다...")
    generate_index(ALL_DAYS, current_dir)
    
    print("\n🎉 완료되었습니다! 브라우저에서 index.html을 열어보세요.")

if __name__ == "__main__":
    main()
