import streamlit as st
import json
import os

# ==========================================
# 1. 配置文件与全局变量
# ==========================================
DATA_FILE = "data_storage.json"

# ==========================================
# 2. 数据层逻辑 (Data Layer)
# ==========================================
def init_data():
    """初始化数据：如果本地不存在 JSON 文件，则创建带有默认演示点位的文件"""
    if not os.path.exists(DATA_FILE):
        default_data = {
            "亚海悬城 (Ascent)":[
                {
                    "name": "B包点防守 - 探B大侦察箭",
                    "skill_type": "侦察箭 (Recon Bolt)",
                    "charge": "2蓄力 (2 Bars)",
                    "bounce": "1弹跳 (1 Bounce)",
                    "description": "站在B包点靠墙箱子上方，紧贴角落。瞄准B大窗户左上角的云层与建筑交界处，使用两段蓄力和一次弹跳。该箭矢会落在B大门外墙上，扫描整个B大通道。",
                    "media_url": "https://images.contentstack.io/v3/assets/bltb6530b271fddd0b1/bltc825c6589eda7717/5eb7cdc6ee88132a6f6cf725/V_AGENTS_5873x3286_Sova_CoreSkills_Recon.jpg"
                }
            ]
        }
        save_data(default_data)

def load_data():
    """从本地 JSON 加载所有点位数据"""
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data):
    """将数据持久化写入本地 JSON"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

# ==========================================
# 3. 视觉样式注入 (Visual Style)
# ==========================================
def inject_custom_css():
    """注入 VALORANT 暗黑主题定制 CSS"""
    st.markdown("""
        <style>
            /* 整体背景与文字颜色 */
            .stApp {
                background-color: #0f1923;
                color: #ece8e1;
            }
            
            /* 侧边栏背景 */
            section[data-testid="stSidebar"] {
                background-color: #1a2733;
                border-right: 1px solid #2b3a4a;
            }
            
            /* 标题文字颜色 (无畏契约红) */
            h1, h2, h3 {
                color: #ff4655 !important;
                font-family: 'Impact', 'Arial Black', sans-serif;
                text-transform: uppercase;
                letter-spacing: 1px;
            }
            
            /* 小标题颜色 (暗青色) */
            h4, h5, h6 {
                color: #00ffcc !important;
            }

            /* 表单保存按钮强调风格 */
            button[data-testid="baseButton-secondaryFormSubmit"] {
                background-color: #ff4655 !important;
                color: #ffffff !important;
                border: 2px solid #ff4655 !important;
                border-radius: 4px;
                font-weight: bold;
                transition: 0.3s;
            }
            button[data-testid="baseButton-secondaryFormSubmit"]:hover {
                background-color: transparent !important;
                color: #ff4655 !important;
            }

            /* 自定义 Info / Warning 框样式展示技能参数 */
            div[data-testid="stInfo"] {
                background-color: rgba(0, 255, 204, 0.1) !important;
                border-left: 4px solid #00ffcc !important;
                color: #ece8e1;
            }
            div[data-testid="stWarning"] {
                background-color: rgba(255, 255, 0, 0.1) !important;
                border-left: 4px solid #ffff00 !important;
                color: #ece8e1;
            }
            div[data-testid="stError"] {
                background-color: rgba(255, 70, 85, 0.1) !important;
                border-left: 4px solid #ff4655 !important;
                color: #ece8e1;
            }
        </style>
    """, unsafe_allow_html=True)


# ==========================================
# 4. 视图与主程序 (UI & App Logic)
# ==========================================
def main():
    # 页面基础配置
    st.set_page_config(page_title="猎枭技能点位库", page_icon="🏹", layout="wide", initial_sidebar_state="expanded")
    
    # 注入样式与初始化数据
    inject_custom_css()
    init_data()
    data = load_data()

    # --- 侧边栏：浏览模式 (选择地图) ---
    st.sidebar.title("🗺️ 战术地图")
    map_list = list(data.keys())
    selected_map = st.sidebar.selectbox("选择地图", map_list) if map_list else None

    # --- 侧边栏：管理员模式 (添加新点位) ---
    st.sidebar.markdown("---")
    with st.sidebar.expander("➕ 添加新点位 (Admin)", expanded=False):
        with st.form("add_lineup_form", clear_on_submit=True):
            st.markdown("##### 录入点位信息")
            # 如果输入了新地图名，则优先使用新地图名
            new_map_input = st.text_input("地图名称 (输入新名称可创建新地图)", value=selected_map if selected_map else "")
            lineup_name = st.text_input("点位名称 (例: B包点-B大侦察箭)*")
            skill_type = st.selectbox("技能类型*",["侦察箭 (Recon Bolt)", "冲击箭 (Shock Bolt)"])
            charge = st.selectbox("蓄力 (Charge)",["0蓄力 (0 Bar)", "1蓄力 (1 Bar)", "2蓄力 (2 Bar)", "满蓄力 (Full)"])
            bounce = st.selectbox("弹跳 (Bounce)",["0弹跳 (0 Bounce)", "1弹跳 (1 Bounce)", "2弹跳 (2 Bounce)"])
            media_url = st.text_input("图片/视频链接 URL*")
            description = st.text_area("详细说明 (站位与瞄点描述)*")

            submitted = st.form_submit_button("💾 保存点位")
            
            # 表单提交逻辑
            if submitted:
                if not new_map_input or not lineup_name or not media_url or not description:
                    st.error("请完善所有必填项（带*号）！")
                else:
                    new_lineup = {
                        "name": lineup_name,
                        "skill_type": skill_type,
                        "charge": charge,
                        "bounce": bounce,
                        "description": description,
                        "media_url": media_url
                    }
                    # 动态添加新地图
                    if new_map_input not in data:
                        data[new_map_input] = []
                    data[new_map_input].append(new_lineup)
                    save_data(data)
                    st.success("✅ 点位添加成功！正在刷新...")
                    st.rerun()  # 立即重新渲染应用

    # --- 主界面：展示点位详情 ---
    st.title("🏹 猎枭 (SOVA) 战术点位库")
    
    if selected_map and selected_map in data and data[selected_map]:
        st.markdown(f"### 📍 当前地图: {selected_map}")
        lineups = data[selected_map]
        
        # 动态生成 Tabs (标签页) 展示不同点位
        lineup_names = [l["name"] for l in lineups]
        tabs = st.tabs(lineup_names)
        
        for idx, tab in enumerate(tabs):
            with tab:
                lineup = lineups[idx]
                
                # 使用列布局显示技能参数
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.info(f"**🌀 技能:** {lineup['skill_type']}")
                with col2:
                    st.warning(f"**⚡ 蓄力:** {lineup['charge']}")
                with col3:
                    st.error(f"**🏓 弹跳:** {lineup['bounce']}")
                
                # 文字说明
                st.markdown("#### 📝 战术说明")
                st.write(lineup['description'])
                
                # 媒体展示 (自适应图片或视频)
                st.markdown("#### 📷 视角参考")
                media_url = lineup['media_url']
                
                try:
                    # 简单判断是否为视频格式
                    if media_url.lower().endswith(('.mp4', '.webm', '.ogg')):
                        st.video(media_url)
                    else:
                        st.image(media_url, use_container_width=True)
                except Exception as e:
                    st.error(f"无法加载媒体，请检查链接是否正确。({e})")
                    
    else:
        # 当没有任何数据时的占位提示
        st.info("👈 左侧选择地图浏览，或在管理员菜单中添加您的第一个战术点位！")


if __name__ == "__main__":
    main()