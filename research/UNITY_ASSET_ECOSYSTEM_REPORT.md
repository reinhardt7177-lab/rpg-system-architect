# Unity RPG 에셋 생태계 확장 조사

조사 기준일: 2026-08-21
범위: Unity 기반 RPG의 2D, 2.5D, 3D, VFX, UI, 애니메이션, 오디오와 공개 GitHub 구현 참고자료

## 1. 결론

가장 안전하고 확장성이 높은 조합은 다음과 같다.

1. **CC0 에셋을 기본 재료층으로 사용한다.** Kenney는 2D·3D·UI·오디오, Quaternius는 로우폴리 3D와 애니메이션, Poly Haven과 ambientCG는 사실적 3D 환경·PBR 재질·HDRI에 적합하다.
2. **Unity 전용 구현은 공식 샘플에서 학습하되, Unity Companion License와 Third-Party Notices를 별도로 추적한다.** 공개 GitHub 저장소라고 해서 범용 오픈소스나 에셋 재배포 허가를 뜻하지 않는다.
3. **Unity Asset Store와 Mixamo는 제작에 유용하지만 오픈 에셋 저장소로 취급하지 않는다.** 완성 게임에 포함하는 사용권과 원본 파일 재배포 권한은 다르다.
4. **2.5D는 독립 에셋 종류가 아니라 합성 파이프라인이다.** Unity 공식 문서도 2D 프로젝트에서 z축을 특수하게 사용해 2.5D를 만들 수 있다고 설명한다. 스프라이트 정렬, 아이소메트릭 Tilemap, 2D/3D 조명, 카메라, 충돌체 규칙을 먼저 고정해야 한다.
5. **에셋 에이전트는 검색보다 검증이 중심이어야 한다.** exact asset page, creator, license URL, commercial use, attribution, raw redistribution, third-party sources, Unity/editor/render-pipeline compatibility를 한 레코드로 묶어야 한다.

## 2. 라이선스 용어를 먼저 분리한다

| 표현 | 실제 의미 | 에이전트 처리 |
|---|---|---|
| Public GitHub | 누구나 저장소를 볼 수 있음 | 라이선스 파일이 없으면 재사용 허가로 간주하지 않음 |
| Open-source code | OSI 계열 코드 라이선스가 있음 | 코드와 동봉 아트의 라이선스를 분리 확인 |
| CC0/open content | 복제·수정·상업 이용 범위가 매우 넓음 | 원본 출처와 다운로드 시점은 계속 기록 |
| Free download | 가격이 0원 | 상업 이용·수정·재배포 권한을 별도 확인 |
| Royalty-free | 사용 때마다 로열티를 내지 않음 | 원본 재판매·재배포가 보통 제한됨 |
| Unity Asset Store EULA | Unity Asset Store 표준 사용권 | 게임에 통합 가능, 추출 가능한 원본 배포는 금지 |
| Unity Companion License | 유효한 Unity 엔진 라이선스와 연결된 사용 허가 | Unity 종속 프로젝트에만 사용하고 고지·제3자 조건 유지 |

Unity Asset Store FAQ는 상업 프로젝트 사용을 허용하지만 에셋이 게임에 통합되어야 하며 최종 사용자가 원본을 추출할 수 있는 형태의 배포는 허용하지 않는다. Unity Companion License는 Unity 엔진을 이용한 저작·배포와 연결된 사용만 허용하며, 동봉된 third-party notices가 있으면 별도 조건을 따른다.

이 문서는 법률 자문이 아니다. 실제 출시 전에는 프로젝트 담당자가 다운로드 당시의 라이선스 원문과 에셋별 고지를 승인해야 한다.

## 3. 추천 에셋 소스

정규화한 상세 레코드는 [`../atlas/unity-asset-sources.yaml`](../atlas/unity-asset-sources.yaml)에 있다.

### 3.1 2D, UI, 아이콘

| 소스 | 강점 | 라이선스/주의 | 추천도 |
|---|---|---|---|
| [Kenney Assets](https://kenney.nl/assets) | 픽셀·벡터·UI·아이콘·타일·오디오, 스타일 일관성 | 에셋 페이지의 게임 에셋은 CC0, 로고는 제외 | A |
| [Game-icons.net](https://game-icons.net/) | RPG 스킬·상태·아이템용 SVG/PNG 아이콘 | CC BY 3.0, 원 저자별 크레딧 필요 | A- |
| [OpenGameArt](https://opengameart.org/) | 2D·3D·음악·SFX를 한 곳에서 탐색 | 항목별 CC0/CC BY/CC BY-SA/OGA-BY/GPL 등이 다름 | B |
| [itch.io Game Assets](https://itch.io/game-assets/free/tag-unity) | 실험적·장르 특화 무료 팩을 찾기 좋음 | 무료 필터는 라이선스가 아님; 개별 페이지 필수 확인 | B- |
| [RPG VFX Pack](https://opengameart.org/content/rpg-vfx-pack) | 8–64 프레임의 2D 주문/VFX 시퀀스 | 페이지에 CC0와 출처가 표시됨 | A- |
| [RPG Icons Set](https://opengameart.org/content/rpg-icons-set) | 245개 64×64 아이콘과 1024×1024 아틀라스 | 페이지는 CC0이나 파생 원본 목록도 함께 보존 | B+ |

Unity 2D에서는 같은 픽셀 아트 세트의 PPU, 필터 모드, 압축, 피벗을 통일하고 Sprite Atlas로 묶어야 한다. URP 2D Renderer는 2D Light, shadow, sprite normal/mask map을 제공한다. 픽셀 아트는 Pixel Perfect Camera를 후보로 둔다.

### 3.2 2.5D

2.5D용 단일 마켓을 찾기보다 다음 세 조합 중 하나를 선택하는 편이 낫다.

| 구성 | 재료 | Unity 핵심 설정 | 적합한 RPG |
|---|---|---|---|
| 아이소메트릭 2D | 타일·스프라이트·normal map | URP 2D Renderer, Custom Axis transparency sorting, Sorting Group | 전술·경영·클래식 CRPG |
| 스프라이트 캐릭터 + 3D 월드 | 2D 캐릭터, 3D 환경·소품 | perspective/orthographic camera, billboard 규칙, depth/sorting 테스트 | HD-2D·디아블로형·탐험 RPG |
| 3D 캐릭터 + 2D 배경/UI | 3D 리그·애니메이션, 2D 배경·VFX | 카메라 고정, 접지 그림자, world-space VFX와 UI 분리 | 횡스크롤·스테이지형 액션 RPG |

2.5D의 가장 큰 실패 원인은 에셋 부족이 아니라 정렬 충돌, 서로 다른 texel/픽셀 밀도, 접지감 부족, 스프라이트와 3D 조명의 불일치다. 에셋 승인 전에 작은 회색박스 씬에서 겹침, 카메라 회전, 계단, 대형 보스, 투사체, 투명 VFX를 함께 검사한다.

### 3.3 3D, 재질, 환경, 애니메이션

| 소스 | 강점 | 라이선스/주의 | 추천도 |
|---|---|---|---|
| [Quaternius](https://quaternius.com/) | 스타일이 통일된 로우폴리 캐릭터·환경·애니메이션 | 공식 FAQ상 모델 CC0 | A |
| [Poly Haven](https://polyhaven.com/) | 고품질 3D 모델·PBR 텍스처·HDRI | 모든 에셋 CC0, API 사용 시 별도 표시 조건 확인 | A |
| [ambientCG](https://ambientcg.com/) | PBR 재질·모델·HDRI와 원시 파일 | 모든 다운로드 에셋·프리뷰가 CC0 | A |
| [Sketchfab](https://sketchfab.com/) | 방대한 다운로드 가능 3D 모델과 라이선스 필터 | CC0/CC BY/NC/ND/SA/Standard가 항목별로 다름 | B |
| [Adobe Mixamo](https://www.mixamo.com/) | 휴머노이드 자동 리깅과 애니메이션 프로토타이핑 | 게임에서 royalty-free 사용 가능, 오픈 에셋이나 원본 재배포 허가로 보지 않음 | B+ |
| [Unity Asset Store](https://assetstore.unity.com/) | Unity 패키지·Prefab·머티리얼·도구의 빠른 통합 | 표준/비표준/Restricted EULA와 seat 범위를 확인 | A- |

3D 에셋은 다운로드 전보다 임포트 후 비용이 크다. 단위와 스케일, forward axis, rig type, root motion, material pipeline, texture channel packing, LOD, collider, lightmap UV, shader variant, draw-call budget을 승인 조건으로 둔다.

### 3.4 VFX와 오디오

| 소스 | 강점 | 라이선스/주의 |
|---|---|---|
| [Unity VFX Graph Samples](https://github.com/Unity-Technologies/VisualEffectGraph-Samples) | GPU VFX Graph 제작 패턴과 완성 씬 | Unity Companion License + Third-Party Licenses |
| [Unity VFX Toolbox](https://github.com/Unity-Technologies/VFXToolbox) | flipbook, texture, point-cache 제작 도구 | Unity Companion License |
| [Effekseer](https://effekseer.github.io/en/index.html) | 2D 시퀀스/3D 효과 제작과 Unity runtime | 도구·Unity runtime 라이선스와 개별 샘플 조건을 분리 |
| [Freesound](https://freesound.org/) | 효과음 검색과 API | 개별 파일이 CC0/CC BY/CC BY-NC 중 하나; 상업 프로젝트는 NC 제외 |
| [Sonniss GameAudioGDC](https://sonniss.com/gameaudiogdc/) | 대규모 프로덕션 SFX 묶음 | 상업 이용·수정 가능, 원본 재배포 금지, AI/ML 학습 금지 |

## 4. 현재 공개된 Unity GitHub 조사

아래 표는 GitHub API를 2026-08-21에 확인한 스냅샷이다. `public + archived=false`는 접근 가능 상태만 뜻하며 유지보수 보증이 아니다. 별표 수는 품질 점수가 아니라 탐색 우선순위를 위한 참고치다. 전체 기계 판독 데이터는 [`unity-open-repositories.yaml`](unity-open-repositories.yaml)에 있다.

| 저장소 | 용도 | 최근 push | 별 | 확인한 라이선스 | 판단 |
|---|---|---:|---:|---|---|
| [Unity 2D Extras](https://github.com/Unity-Technologies/2d-extras) | Tilemap brush/rule tile 확장 | 2026-01-16 | 1,627 | Unity Companion | 2D 제작 도구로 우선 검토 |
| [Unity 2D Tech Demos](https://github.com/Unity-Technologies/2d-techdemos) | Tilemap·Physics2D 예제와 에셋 | 2026-03-13 | 1,015 | MIT | 2D/아이소메트릭 학습에 적합 |
| [Unity Playground](https://github.com/Unity-Technologies/UnityPlayground) | 단순 2D 물리 게임 구성 | 2026-05-01 | 972 | MIT | 빠른 프로토타입에 적합 |
| [VFX Graph Samples](https://github.com/Unity-Technologies/VisualEffectGraph-Samples) | VFX Graph 샘플 | 2024-11-19 | 2,115 | Unity Companion + third-party | Unity 6 프로젝트지만 의존성 고정 후 참조 |
| [VFX Toolbox](https://github.com/Unity-Technologies/VFXToolbox) | VFX 제작 보조 도구 | 2025-05-19 | 1,266 | Unity Companion | 아트 파이프라인 후보 |
| [Boat Attack](https://github.com/Unity-Technologies/BoatAttack) | URP 환경·물·모바일 데모 | 2025-12-05 | 2,777 | Unity Companion | 프로젝트 버전이 2020.3이므로 이식 비용 평가 |
| [Boss Room](https://github.com/Unity-Technologies/com.unity.multiplayer.samples.coop) | 협동 RPG 능력·지연 은폐·네트워크 패턴 | 2026-07-27 | 1,971 | Unity Companion + third-party | 멀티플레이 RPG 최우선 참고 |
| [ECS Samples](https://github.com/Unity-Technologies/EntityComponentSystemSamples) | DOTS/ECS 패턴과 성능 예제 | 2026-08-20 | 8,168 | Unity Companion | 대규모 전투 연구용 |
| [Megacity Metro](https://github.com/Unity-Technologies/megacity-metro) | Unity 6, URP, Entities, 대규모 네트워크 | 2026-04-10 | 1,164 | Unity Companion | 군중·대규모 씬 참고, 범위 큼 |
| [FPS Sample](https://github.com/Unity-Technologies/FPSSample) | 전투·네트워크·애니메이션 대형 샘플 | 2025-10-23 | 5,128 | Unity Companion | 루트 Unity 2018.3, 현대 프로젝트에는 개념만 이식 |
| [Gameplay Ability System for Unity](https://github.com/No78Vino/gameplay-ability-system-for-unity) | 태그·효과·능력 기반 커뮤니티 GAS | 2026-07-02 | 834 | MIT | 코드 리뷰 후 실험 어댑터 후보 |
| [Yarn Spinner for Unity](https://github.com/YarnSpinnerTool/YarnSpinner-Unity) | 대화·분기 내러티브 | 2026-08-07 | 818 | MIT | 퀘스트/대화 모듈 후보 |
| [Effekseer for Unity](https://github.com/effekseer/EffekseerForUnity) | Effekseer 효과 재생 runtime | 2026-08-13 | 65 | MIT | 툴 체인을 선택할 때 후보 |

### 공개되어 있지만 바로 재사용하지 않는 관찰 목록

- `Unity-Technologies/2d-animation-samples`: public, archived=false지만 루트에서 명시적 LICENSE 파일을 확인하지 못했다. 학습 링크로만 유지한다.
- `Unity-Technologies/game-programming-patterns-demo`: public, archived=false지만 루트에서 명시적 LICENSE 파일을 확인하지 못했다.
- `inkle/ink-unity-integration`: public, archived=false지만 GitHub API가 라이선스를 식별하지 못했고 루트 LICENSE도 확인되지 않았다.

이 목록은 “쓸 수 없다”는 판정이 아니라 **승인 전 권한 확인이 더 필요하다**는 뜻이다.

## 5. Unity 파이프라인별 권장 기준

### 2D

- Unity editor와 URP/2D package 버전을 먼저 고정한다.
- PPU, reference resolution, pivot, filter, compression, Sprite Atlas 규칙을 아트 바이블에 둔다.
- 대형 보스·다중 파츠 캐릭터는 Sorting Group과 VFX sorting layer를 함께 시험한다.
- normal/mask secondary texture를 사용할지 팩 단위로 결정한다.
- Android/WebGL 목표라면 texture max size, atlas page, overdraw, particle 수를 낮은 tier에서 먼저 검증한다.

### 2.5D

- `camera_model`, `world_axis`, `sorting_strategy`, `lighting_model`, `grounding_strategy`를 에셋 검색 전에 확정한다.
- 아이소메트릭 Tilemap은 URP 2D Renderer의 transparency sort axis와 SRP batching 조건을 검증한다.
- SpriteRenderer와 MeshRenderer가 교차하는 장면에서 투명 VFX, 그림자, DOF, post-processing을 동시에 시험한다.
- 2D와 3D 에셋의 색공간·명암 대비·텍셀 밀도를 하나의 화면 기준으로 정규화한다.

### 3D

- 범용 PC·콘솔·모바일 대응이면 URP를 기본 후보로 두되, 실제 플랫폼과 비주얼 목표로 결정한다.
- HDRP 전용 셰이더/머티리얼을 URP 프로젝트로 가져오는 비용을 에셋 가격과 별도로 계산한다.
- FBX/GLB 원본, rig/avatar, animation clips, material conversion, LOD/collider 생성 비용을 기록한다.
- 소스 파일이 있어도 배포 권한이 없는 경우 저장소에는 URL과 provenance만 기록한다.

## 6. 에이전트에 반영할 확장

이번 조사에 따라 다음을 구현한다.

1. `asset-record` JSON Schema와 YAML 템플릿을 추가한다.
2. Asset Scout를 Unity editor/render pipeline/dimension/platform/license별 다단계 게이트로 확장한다.
3. `SYSTEM.md`의 `/asset` 모드가 검색 결과가 아니라 승인 가능한 에셋 레코드와 대체 후보를 반환하도록 강화한다.
4. 에셋 소스 카탈로그와 공개 GitHub 스냅샷을 기계 판독 YAML로 제공한다.
5. 향후 link rot, repository archived 상태, license hash 변경을 자동 검사하는 작업을 로드맵에 둔다.

## 7. 다음 확장 우선순위

| 순서 | 작업 | 완료 조건 |
|---:|---|---|
| 1 | Unity 2D/2.5D/3D vertical-slice brief | 카메라·파이프라인·플랫폼·성능 예산 확정 |
| 2 | CC0 후보 팩 조합 | 캐릭터/환경/UI/VFX/SFX 최소 1세트씩 승인 |
| 3 | Import sandbox | 원본과 변환본 분리, 자동 import preset, dependency report |
| 4 | Runtime readability test | 보스 telegraph, occlusion, 색각 대체 신호, 효과 밀도 통과 |
| 5 | Provenance automation | credits/third-party notice 자동 생성, stale URL/license diff 경고 |

## 8. 1차 출처

- [Unity 2D game creation workflow](https://docs.unity3d.com/6000.1/Documentation/Manual/2d-game-creation-wokflow.html)
- [Unity render-pipeline feature comparison](https://docs.unity3d.com/Manual/render-pipelines-feature-comparison.html)
- [Unity URP 2D lighting](https://docs.unity3d.com/6000.0/Documentation/Manual/urp/2d-index.html)
- [Unity Pixel Perfect Camera](https://docs.unity3d.com/Manual/urp/2d-pixelperfect.html)
- [Unity isometric Tilemap with URP 2D](https://docs.unity3d.com/Packages/com.unity.render-pipelines.universal@15.0/manual/2D/tilemap-renderer-2d-renderer.html)
- [Unity Asset Store EULA FAQ](https://assetstore.unity.com/browse/eula-faq)
- [Unity Companion License](https://unity.com/legal/licenses/unity-companion-license)
- [Kenney license FAQ](https://kenney.nl/support)
- [Poly Haven asset license](https://polyhaven.com/license)
- [ambientCG license](https://docs.ambientcg.com/license/)
- [Quaternius FAQ](https://quaternius.com/faq.html)
- [Game-icons.net terms](https://game-icons.net/about.html)
- [Sketchfab license filters](https://sketchfab.com/blogs/community/refine-downloadable-model-searches-with-new-license-filters/)
- [Adobe Mixamo FAQ](https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html)
- [Freesound license FAQ](https://freesound.org/help/faq/#licenses)
- [Sonniss GameAudioGDC license](https://sonniss.com/gdc-bundle-license/)
- [Effekseer](https://effekseer.github.io/en/index.html)
